import importlib.machinery
import importlib.util
import json,os,re,shutil,subprocess,tempfile,unittest
from pathlib import Path
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
 loader=importlib.machinery.SourceFileLoader(name,str(path));spec=importlib.util.spec_from_loader(name,loader)
 module=importlib.util.module_from_spec(spec);loader.exec_module(module);return module

class RefinementTests(unittest.TestCase):
 def test_presets_curve_and_timing_invariants(self):
  presets=sorted((ROOT/'animations').glob('*.lua'))
  self.assertEqual(len(presets),19)
  expected_leaves={'windows','windowsIn','windowsOut','windowsMove','layers','layersIn','layersOut','fadeLayersIn','fadeLayersOut','fadeIn','fadeOut','fade','fadeDim','workspaces','specialWorkspace'}
  curve_re=re.compile(r'hl\.curve\("([^"]+)",\s*\{\s*type\s*=\s*"bezier",\s*points\s*=\s*\{\s*\{\s*([0-9.]+)\s*,\s*([0-9.]+)\s*\}\s*,\s*\{\s*([0-9.]+)\s*,\s*([0-9.]+)\s*\}\s*\}\s*\}')
  anim_re=re.compile(r'hl\.animation\(\{\s*leaf\s*=\s*"([^"]+)"[^}]*speed\s*=\s*([0-9.]+)[^}]*bezier\s*=\s*"([^"]+)"')
  for preset in presets:
   text=preset.read_text()
   curves={name:(float(x0),float(y0),float(x1),float(y1)) for name,x0,y0,x1,y1 in curve_re.findall(text)}
   anims={leaf:(float(speed),bezier) for leaf,speed,bezier in anim_re.findall(text)}
   self.assertTrue(curves,preset.name)
   self.assertEqual(set(anims.keys()),expected_leaves,preset.name)
   for cname,(x0,y0,x1,y1) in curves.items():
    self.assertTrue(0.0<=x0<=1.0 and 0.0<=x1<=1.0,f'{preset.name}:{cname}')
    if y0>0.5:
     self.assertGreaterEqual(x0,0.08,f'{preset.name}:{cname}')
    else:
     self.assertLess(x1,0.95,f'{preset.name}:{cname}')
   for leaf,(speed,bezier) in anims.items():
    self.assertGreater(speed,0.0,f'{preset.name}:{leaf}')
    self.assertIn(bezier,curves,f'{preset.name}:{leaf}')
   self.assertLessEqual(anims['fadeIn'][0],anims['windowsIn'][0],preset.name)
   self.assertLessEqual(anims['fadeOut'][0],anims['windowsOut'][0],preset.name)
   self.assertLessEqual(anims['fadeLayersIn'][0],anims['layersIn'][0],preset.name)
   self.assertLessEqual(anims['fadeLayersOut'][0],anims['layersOut'][0],preset.name)

 def test_motion_invalid_and_read_queries_do_not_write(self):
  with tempfile.TemporaryDirectory() as folder:
   env=dict(os.environ,HOME=folder,XDG_CONFIG_HOME=folder+'/config',XDG_STATE_HOME=folder+'/state')
   env.pop('HYPRLAND_INSTANCE_SIGNATURE',None)
   cli=ROOT/'bin/omarchy-animation-style'
   self.assertEqual(subprocess.run([cli,'current'],env=env,capture_output=True).returncode,0)
   self.assertNotEqual(subprocess.run([cli,'set','../invalid'],env=env,capture_output=True).returncode,0)
   self.assertFalse(Path(folder+'/state').exists())

 def test_motion_all_presets_and_rollback(self):
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder);config=root/'config/hypr';state=root/'state/omarchy'
   shutil.copytree(ROOT/'animations',config/'animations')
   env=dict(os.environ,HOME=folder,XDG_CONFIG_HOME=str(root/'config'),XDG_STATE_HOME=str(root/'state'))
   env.pop('HYPRLAND_INSTANCE_SIGNATURE',None)
   cli=ROOT/'bin/omarchy-animation-style'
   for source in (config/'animations').glob('*.lua'):
    self.assertEqual(subprocess.run([cli,'set',source.stem],env=env,capture_output=True).returncode,0)
    subprocess.run(['luac','-p',str(config/'animations.lua')],check=True,capture_output=True)
   target=config/'animations.lua';before=target.read_bytes();selected=(state/'animation-style').read_bytes()
   binary=root/'bin';binary.mkdir();stub=binary/'hyprctl'
   stub.write_text('#!/bin/sh\nexit 9\n');stub.chmod(0o755)
   env.update(PATH=str(binary)+':'+os.environ['PATH'],HYPRLAND_INSTANCE_SIGNATURE='fixture')
   self.assertNotEqual(subprocess.run([cli,'set','cosmic'],env=env,capture_output=True).returncode,0)
   self.assertEqual(target.read_bytes(),before);self.assertEqual((state/'animation-style').read_bytes(),selected)

if __name__=="__main__": unittest.main(verbosity=2)
