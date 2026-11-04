#!/usr/bin/env python3
"""12-second, terminal-only Hyprland preset captures. No personal apps are opened."""
import argparse, fcntl, hashlib, json, os, re, shutil, signal, socket, subprocess as sp, sys, threading, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
HOME = Path.home()
SOURCES = Path(__file__).resolve().parent
BASE = Path(os.environ.get('OMARCHY_MOTION_WORKDIR',HOME/'Work/motion-preset-preview'))
REPO = Path(os.environ.get('OMARCHY_MOTION_REPO',SOURCES.parent if (SOURCES.parent/'animations').is_dir() else HOME/'Work/omarchy-public-release/omarchy-motion-presets'))
CONFIG = HOME/'.config/hypr/animations.lua'
STATE = HOME/'.local/state/omarchy'
PROCS = []
REC = None

def run(args, check=True):
    original_command=str(args[0])
    if original_command == "ffmpeg": args=["nice","-n","10",*args]
    r = sp.run(list(map(str,args)), capture_output=True, text=True, timeout=180 if original_command == "ffmpeg" else 20)
    if check and r.returncode: raise RuntimeError(f'{args[0]} failed: {r.stderr[-400:]}')
    return r.stdout.strip()

def query(name): return json.loads(run(['hyprctl','-j',name]))
def action(name, **kw):
    val = lambda v: str(v).lower() if isinstance(v,bool) else json.dumps(v)
    out=run(['hyprctl','dispatch','hl.dsp.'+name+'({'+','.join(k+'='+val(v) for k,v in kw.items())+'})'])
    if out not in ('','ok'): raise RuntimeError(out)

def reload():
    run(['hyprctl','reload'])
    errors=run(['hyprctl','configerrors'])
    if errors not in ('','ok'): raise RuntimeError('Hyprland config errors: '+errors)

def stop_recording():
    global REC
    if REC and REC.poll() is None:
        REC.send_signal(signal.SIGINT)
        try: REC.wait(timeout=8)
        except sp.TimeoutExpired: REC.kill(); REC.wait()
    REC=None

def cleanup_windows():
    for p in PROCS:
        if p.poll() is None:
            try: os.killpg(p.pid, signal.SIGTERM)
            except ProcessLookupError: pass
    for p in PROCS:
        try: p.wait(timeout=2)
        except sp.TimeoutExpired: os.killpg(p.pid,signal.SIGKILL); p.wait()
    PROCS.clear()

def restore(folder):
    stop_recording(); cleanup_windows()
    state=json.loads((folder/'before.json').read_text())
    if state.get('appid'):
        for client in query('clients'):
            if client['class'] == state['appid']:
                action('window.close',window='address:'+client['address'])
    for item in state['files']:
        path=Path(item['path'])
        if item['backup'] is None: path.unlink(missing_ok=True)
        else:
            path.write_bytes((folder/item['backup']).read_bytes()); path.chmod(item['mode'])
    reload()
    run(['omarchy-shell','notifications','setDnd',state['dnd']])
    action('focus',workspace=state['workspace'])
    if state['focus']: action('focus',window='address:'+state['focus'])
    action('cursor.move',**state['cursor'])
    (folder/'RESTORED').write_text('Original motion files, notification mode, workspace, focus and cursor restored.\n')

class Guard:
    def __init__(self, mon, workspaces, appid):
        self.mon=mon; self.ws=set(workspaces); self.appid=appid; self.error=None
        self.recording=False; self.done=False
        self.sock=socket.socket(socket.AF_UNIX,socket.SOCK_STREAM)
        self.sock.connect(str(Path(os.environ['XDG_RUNTIME_DIR'])/'hypr'/os.environ['HYPRLAND_INSTANCE_SIGNATURE']/'.socket2.sock'))
        self.sock.settimeout(.2)
        self.thread=threading.Thread(target=self.events,daemon=True); self.thread.start()
    def events(self):
        buf=''
        try:
            while not self.done:
                try: data=self.sock.recv(65536)
                except socket.timeout: continue
                if not data: raise RuntimeError('Compositor event stream disconnected')
                buf+=data.decode(errors='replace')
                while '\n' in buf:
                    line,buf=buf.split('\n',1)
                    if not self.recording: continue
                    kind,_,payload=line.partition('>>')
                    if kind=='workspacev2' and payload.split(',')[0] not in self.ws:
                        self.error='An unrelated workspace appeared; take discarded.'
                    elif kind=='openwindow' and payload.split(',')[1] in self.ws and payload.split(',')[2]!=self.appid:
                        self.error='An unrelated window entered the demo; take discarded.'
                    elif kind=='activespecial' and payload.split(',')[0]: self.error='Special workspace opened; take discarded.'
                    elif kind=='openlayer' and payload not in ('omarchy-background','omarchy-bar'): self.error='Unexpected overlay opened; take discarded.'
                    elif kind=='lock': self.error='Desktop locked; take discarded.'
        except Exception as e: self.error=str(e)
    def check(self):
        if self.error: raise RuntimeError(self.error)
        monitors=query('monitors'); m=next(x for x in monitors if x['name']==self.mon['name'])
        if str(m['activeWorkspace']['id']) not in self.ws or m['specialWorkspace']['id']!=0:
            raise RuntimeError('Capture left the reserved workspaces; take discarded.')
        if any(m.get(k)!=self.mon.get(k) for k in ['width','height','scale','transform','x','y']):
            raise RuntimeError('Display geometry changed; take discarded.')
        for c in query('clients'):
            if str(c['workspace']['id']) in self.ws and c['class']!=self.appid:
                raise RuntimeError('Unrelated window in demo workspace; take discarded.')
        layers=query('layers')[self.mon['name']]['levels']
        for level,items in layers.items():
            for layer in items:
                if layer.get('alpha',1)>0 and layer['namespace'] not in ('omarchy-background','omarchy-bar'):
                    raise RuntimeError('Unexpected desktop overlay; take discarded.')
    def wait(self, seconds):
        end=time.monotonic()+seconds
        while time.monotonic()<end:
            self.check(); time.sleep(min(.12,max(0,end-time.monotonic())))
    def close(self): self.recording=False; self.done=True; self.thread.join(timeout=1); self.sock.close()

def spawn(appid, demo, kind, preset):
    env=os.environ.copy(); env.update(HOME=str(demo),XDG_CONFIG_HOME=str(demo/'config'),XDG_STATE_HOME=str(demo/'state'),HISTFILE='/dev/null',SHELL='/bin/bash')
    if kind=='editor':
        cmd=['nvim','--clean','-n','-i','NONE','-c','set noshowmode noruler laststatus=0 signcolumn=no','-c','set statusline=Motion\\ Demo','-c','set nomodified',str(demo/'motion.py')]
    elif kind=='matrix': cmd=['cmatrix','-b','-u','3','-C','cyan']
    else: cmd=[sys.executable,str(SOURCES/'terminal-demo.py'),preset]
    p=sp.Popen(['foot','-c','/dev/null','-o','font=monospace:size=12','-o','colors.background=101419','-o','colors.foreground=d9e4ed','-o','colors.alpha=1.0','-o','pad=22x18','-a',appid,'-T','Motion Preview · '+kind.title(),'-D',str(demo),*cmd],env=env,stdout=sp.DEVNULL,stderr=sp.DEVNULL,start_new_session=True)
    PROCS.append(p)
    return p

def find_window(appid, pid):
    for _ in range(30):
        found=[c for c in query('clients') if c['class']==appid and c['pid']==pid]
        if found: return 'address:'+found[0]['address']
        time.sleep(.04)
    raise RuntimeError('Demo terminal did not open')

def capture(preset, monitor, ws, appid, demo, folder, guard):
    global REC
    cleanup_windows()
    run(['omarchy-animation-style','set',preset]); reload()
    action('focus',workspace=ws[0]); guard.wait(1.0)
    raw=folder/(preset+'.raw.mp4'); log=(folder/(preset+'.recorder.log')).open('w')
    guard.check(); guard.recording=True
    REC=sp.Popen(['gpu-screen-recorder','-w',monitor['name'],'-f','60','-fm','cfr','-k','h264','-q','very_high','-cursor','no','-exclude-metadata','yes','-o',str(raw)],stdout=sp.DEVNULL,stderr=log)
    try:
        guard.wait(.65)
        if REC.poll() is not None: raise RuntimeError('Recorder failed; see private recorder log')
        t=time.monotonic()
        def at(second): guard.wait(max(0,t+second-time.monotonic()))
        spawn(appid,demo,'dashboard',preset); at(1.2)
        spawn(appid,demo,'editor',preset); at(2.4)
        p=spawn(appid,demo,'matrix',preset); matrix=find_window(appid,p.pid); at(3.5)
        action('window.float',action='enable',window=matrix); at(4.1)
        action('window.resize',x=700,y=410,relative=False,window=matrix); at(4.7)
        action('window.float',action='disable',window=matrix); at(5.2)
        action('window.move',workspace=ws[1],follow=False,window=matrix); at(5.8)
        action('focus',workspace=ws[1]); at(6.5)
        spawn(appid,demo,'dashboard',preset); at(7.4)
        action('focus',workspace=ws[0]); at(8.2)
        action('focus',workspace=ws[1]); at(8.9)
        action('window.close',window=matrix); at(9.7)
        action('focus',workspace=ws[0]); at(10.3)
        own=[c for c in query('clients') if c['class']==appid and str(c['workspace']['id'])==ws[0]]
        if own: action('window.close',window='address:'+own[-1]['address'])
        at(11.35)
        guard.check(); stop_recording(); guard.check()
        guard.recording=False
        return raw
    except BaseException:
        stop_recording(); raw.unlink(missing_ok=True); raise
    finally: guard.recording=False; log.close(); cleanup_windows()

def encode(raw, preset, folder, monitor):
    out=folder/'encoded'; out.mkdir(exist_ok=True)
    # Remove desktop status bar and its title, clock, workspace and account labels.
    crop=max(40,round(monitor['reserved'][1]*monitor['scale'])+6); crop+=crop%2
    vf=f'crop=iw:ih-{crop}:0:{crop},scale=1440:-2,setsar=1,fps=60'
    mp4=out/(preset+'.mp4'); webm=out/(preset+'.webm')
    common=['ffmpeg','-v','error','-y','-i',raw,'-t','12','-an','-map_metadata','-1','-vf',vf]
    run([*common,'-c:v','libx264','-preset','veryfast','-crf','20','-threads','2','-pix_fmt','yuv420p','-movflags','+faststart',mp4])
    run([*common,'-c:v','libvpx-vp9','-deadline','realtime','-cpu-used','6','-row-mt','1','-threads','2','-b:v','0','-crf','34',webm])
    info=[]
    for path in [mp4,webm]:
        meta=json.loads(run(['ffprobe','-v','error','-show_format','-show_streams','-of','json',path]))
        duration=float(meta['format']['duration'])
        if not 10<=duration<=12.05 or any(s['codec_type']=='audio' for s in meta['streams']): raise RuntimeError('Output duration/audio check failed')
        info.append({'name':path.name,'duration':duration,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
    return info

def save_exports(folder, items):
    videos=HOME/'Videos/Omarchy Motion Presets'; videos.mkdir(parents=True,exist_ok=True)
    showcase=REPO/'assets/showcase'; showcase.mkdir(parents=True,exist_ok=True)
    backup=folder/'previous-media'; backup.mkdir(exist_ok=True)
    for item in items:
        name=item['name']; source=folder/'encoded'/name
        if hashlib.sha256(source.read_bytes()).hexdigest()!=item['sha256']:
            raise RuntimeError('Encoded media checksum changed: '+name)
        destinations=[videos/name,showcase/name] if name.endswith('.mp4') else [showcase/name]
        for dest in destinations:
            if dest.exists():
                if hashlib.sha256(dest.read_bytes()).hexdigest()==item['sha256']: continue
                previous=backup/(('videos-' if dest.parent==videos else 'repo-')+name)
                if not previous.exists(): shutil.copy2(dest,previous)
            temporary=dest.with_name('.'+dest.name+'.tmp')
            try:
                shutil.copy2(source,temporary)
                os.replace(temporary,dest)
            finally: temporary.unlink(missing_ok=True)
        print('Saved: '+', '.join(str(p) for p in destinations),flush=True)


def export_preset(folder,preset,monitor):
    print('Converting in background: '+preset,flush=True)
    items=encode(folder/(preset+'.raw.mp4'),preset,folder,monitor)
    save_exports(folder,items)
    (folder/(preset+'.export.json')).write_text(json.dumps({'clips':items},indent=2)+'\n')
    return items


def _main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--only',nargs='+'); parser.add_argument('--all',action='store_true'); parser.add_argument('--list',action='store_true'); parser.add_argument('--recover',type=Path)
    parser.add_argument('--jobs',type=int,default=2,choices=range(1,5),help='Background conversion workers (default: 2)')
    parser.add_argument('--countdown',type=int,default=5,choices=range(0,61),metavar='SECONDS',help='Wait before touching the desktop (default: 5)')
    parser.add_argument('--encode-run',type=Path,help='Encode a successfully captured run without recording again')
    args=parser.parse_args()
    if args.recover: restore(args.recover); return
    presets=run(['omarchy-animation-style','list']).splitlines()
    if args.list: print('\n'.join(presets)); return
    targets=args.only or presets
    if any(p not in presets or not re.fullmatch('[a-z0-9-]+',p) for p in targets): parser.error('Unknown preset')
    for cmd in ['hyprctl','foot','nvim','cmatrix','gpu-screen-recorder','ffmpeg','ffprobe','omarchy-shell']:
        if not shutil.which(cmd): raise RuntimeError('Missing dependency: '+cmd)
    pool=ThreadPoolExecutor(max_workers=args.jobs,thread_name_prefix='motion-export')
    futures=[]
    if args.encode_run:
        folder=args.encode_run; plan=json.loads((folder/'plan.json').read_text()); targets=plan['presets']; monitor=plan['monitor']
        if not (folder/'CAPTURE_COMPLETE').exists(): raise RuntimeError('Run was not fully captured')
        for preset in targets: futures.append(pool.submit(export_preset,folder,preset,monitor))
    else:
        for remaining in range(args.countdown,0,-1):
            print(f'Starting in {remaining} seconds. Close any windows you want closed.',flush=True)
            time.sleep(1)
        folder=BASE/'runs'/time.strftime('%Y%m%d-%H%M%S'); folder.mkdir(parents=True,mode=0o700)
        monitor=next(m for m in query('monitors') if m['focused'])
        if monitor['specialWorkspace']['id']: raise RuntimeError('Close special workspace before recording')
        used={str(c['workspace']['id']) for c in query('clients')}|{str(m['activeWorkspace']['id']) for m in query('monitors')}
        ws=next(([str(n),str(n+1)] for n in range(81,180,2) if str(n) not in used and str(n+1) not in used),None)
        if not ws: raise RuntimeError('No empty demo workspaces')
        files=[]
        for i,path in enumerate([CONFIG,*[STATE/n for n in ['animation-style','animation-intensity','reduced-motion']]]):
            entry={'path':str(path),'backup':None,'mode':0o600}
            if path.exists():
                entry.update(backup=f'before-{i}',mode=path.stat().st_mode&0o777); (folder/entry['backup']).write_bytes(path.read_bytes())
            files.append(entry)
        before={'files':files,'workspace':str(monitor['activeWorkspace']['id']),'focus':query('activewindow').get('address'),'cursor':query('cursorpos'),'dnd':run(['omarchy-shell','notifications','isDnd'])}
        (folder/'before.json').write_text(json.dumps(before,indent=2))
        (folder/'plan.json').write_text(json.dumps({'presets':targets,'monitor':monitor},indent=2))
        demo=folder/'demo'; demo.mkdir(); (demo/'motion.py').write_text('import math\n\nclass Particle:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n        self.phase = 0.0\n\n    def update(self, dt):\n        self.phase += dt\n        self.x += math.cos(self.phase)\n        self.y += math.sin(self.phase)\n\nparticles = [\n    Particle(x, 0)\n    for x in range(24)\n]\n\nfor particle in particles:\n    particle.update(0.016)\n')
        guard=None
        try:
            run(['omarchy-shell','notifications','setDnd','on'])
            run(['omarchy-animation-style','reduced-motion','set','false'])
            run(['omarchy-animation-style','intensity','set','balanced'])
            action('focus',workspace=ws[0]); time.sleep(1.5)
            appid='omarchy-motion-preview-'+str(os.getpid())
            before['appid']=appid
            (folder/'before.json').write_text(json.dumps(before,indent=2))
            guard=Guard(monitor,ws,appid)
            for i,preset in enumerate(targets,1):
                print(f'Capturing {i}/{len(targets)}: {preset}',flush=True)
                capture(preset,monitor,ws,appid,demo,folder,guard)
                (folder/(preset+'.captured')).write_text('Take passed capture guards.\n')
                futures.append(pool.submit(export_preset,folder,preset,monitor))
                for future in futures:
                    if future.done(): future.result()
            (folder/'CAPTURE_COMPLETE').write_text('All takes passed workspace/window/overlay guards.\n')
        finally:
            try:
                if guard: guard.close()
                restore(folder)
            finally:
                # Failed captures never launch more recording; completed safe takes may finish exporting.
                if sys.exc_info()[0] is not None:
                    for future in futures: future.cancel()
                    pool.shutdown(wait=True,cancel_futures=True)
    results=[]
    try:
        for future in as_completed(futures):
            results+=future.result()
            (folder/'export-progress.json').write_text(json.dumps({'clips':results},indent=2)+'\n')
    finally:
        pool.shutdown(wait=True,cancel_futures=True)
    results.sort(key=lambda item:item['name'])
    (folder/'manifest.json').write_text(json.dumps({'clips':results,'guard':'Reserved workspaces; exact app ID; overlays rejected; status bar cropped; silent; metadata removed.'},indent=2)+'\n')
    print(f'Complete: {len(targets)} MP4 + {len(targets)} WebM. Run: {folder}',flush=True)

def main():
    BASE.mkdir(parents=True,exist_ok=True)
    with (BASE/'.lock').open('w') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        return _main()


def interrupted(signum, frame): raise KeyboardInterrupt('Recording interrupted')
if __name__=='__main__':
    signal.signal(signal.SIGHUP,signal.SIG_IGN)
    signal.signal(signal.SIGTERM,interrupted)
    signal.signal(signal.SIGINT,interrupted)
    try: main()
    except (Exception,KeyboardInterrupt) as e: print('Stopped: '+str(e),file=sys.stderr); sys.exit(1)
