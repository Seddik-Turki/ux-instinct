"""Prepare a clean disposable study checkout only."""
import subprocess as sp,sys,shutil,json
from pathlib import Path
root=Path('dashboard')
if sp.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()!='de00d9aecf83d50a2aba9770fdf25c4811b39281':sys.exit('Checkout revision mismatch')
if sp.check_output(['git','status','--porcelain'],cwd=root) or (root/'node_modules').exists():sys.exit('Use a fresh dashboard checkout')
meta=json.loads((root/'package.json').read_text())
meta['dependencies']['react-is']='19.3.1'
(root/'package.json').write_text(json.dumps(meta,indent=2)+'\n',encoding='utf8')
shutil.copyfile('dashboard-lock.json',root/'package-lock.json')
sp.run([shutil.which('npm.cmd') or shutil.which('npm'),'ci','--ignore-scripts','--no-audit','--no-fund','--legacy-peer-deps'],cwd=root,check=True)
