import sys,runpy
from pathlib import Path
sys.path.insert(0,str(Path.cwd().parent/'research-97'))
import build
base=build.elem
def field(p,k):
 if k=='send' and build.t.cfg[k]=='inside':
  return p.locator(build.t.cfg['msg'][6:]).first.content_frame.locator('button').first
 return base(p,k)
build.elem=field
sys.argv=sys.argv[1:]
runpy.run_path(sys.argv[0],run_name='__main__')
