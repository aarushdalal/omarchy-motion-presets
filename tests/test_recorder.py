"""Offline recorder tests; no compositor, apps or recording processes are started."""
import hashlib, importlib.util, json, sys, tempfile, threading, unittest
from pathlib import Path
from unittest.mock import patch

class RecorderTests(unittest.TestCase):
    def load(self):
        spec=importlib.util.spec_from_file_location('recorder',Path(__file__).resolve().parents[1]/'bin/record-showcase.py')
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module

    def test_conversion_overlaps_next_capture_and_exports_named_files(self):
        m=self.load(); started=threading.Event(); next_capture=threading.Event()
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);m.BASE=root/'work';m.BASE.mkdir();m.HOME=root;m.REPO=root/'repo';m.CONFIG=root/'animations.lua';m.CONFIG.write_text('original');m.STATE=root/'state'
            monitor={'name':'TEST','focused':True,'activeWorkspace':{'id':1},'specialWorkspace':{'id':0}}
            m.run=lambda args,check=True:'default\ncosmic' if args[:2]==['omarchy-animation-style','list'] else 'off'
            m.query=lambda name:{'monitors':[monitor],'clients':[],'activewindow':{},'cursorpos':{'x':1,'y':1}}[name]
            m.action=lambda *a,**kw:None;m.restore=lambda folder:None
            class Guard:
                def __init__(self,*args):pass
                def close(self):pass
            m.Guard=Guard
            def capture(preset,*args):
                if preset=='cosmic':
                    self.assertTrue(started.wait(3),'Conversion did not start before the next capture')
                    next_capture.set()
            m.capture=capture
            def encode(raw,preset,folder,monitor):
                if preset=='default':
                    started.set();self.assertTrue(next_capture.wait(3))
                out=folder/'encoded';out.mkdir(exist_ok=True);items=[]
                for ext in ['mp4','webm']:
                    path=out/(preset+'.'+ext);path.write_bytes((preset+ext).encode())
                    items.append({'name':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'duration':12})
                return items
            m.encode=encode
            with patch.object(sys,'argv',['record.py','--countdown','0']),patch.object(m.shutil,'which',return_value='/fake/tool'),patch.object(m.time,'sleep'):
                m.main()
            for preset in ['default','cosmic']:
                self.assertTrue((root/'Videos/Omarchy Motion Presets'/(preset+'.mp4')).is_file())
                for ext in ['mp4','webm']:self.assertTrue((m.REPO/'assets/showcase'/(preset+'.'+ext)).is_file())
            self.assertFalse(list((root/'Videos').rglob('*.tmp')))
            folder=next((m.BASE/'runs').iterdir())
            self.assertEqual(len(json.loads((folder/'manifest.json').read_text())['clips']),4)

    def test_atomic_exports_preserve_original_on_replacement(self):
        m=self.load()
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);m.HOME=root;m.REPO=root/'repo';folder=root/'run';(folder/'encoded').mkdir(parents=True)
            dest=m.REPO/'assets/showcase/tokyo.mp4';dest.parent.mkdir(parents=True);dest.write_bytes(b'original')
            source=folder/'encoded/tokyo.mp4';source.write_bytes(b'new')
            items=[{'name':'tokyo.mp4','sha256':hashlib.sha256(b'new').hexdigest()}]
            m.save_exports(folder,items);m.save_exports(folder,items)
            self.assertEqual((folder/'previous-media/repo-tokyo.mp4').read_bytes(),b'original')
            self.assertEqual(dest.read_bytes(),b'new')
            source.write_bytes(b'corrupt')
            with self.assertRaises(RuntimeError):m.save_exports(folder,items)
            self.assertEqual(dest.read_bytes(),b'new')

if __name__=='__main__':unittest.main(verbosity=2)
