from pathlib import Path
import shutil,subprocess,sys,json,hashlib
old=Path('../research-497')
assert not Path('freeze.json').exists()
for glob in ['*.py','*.js','base.html']:
 for f in old.glob(glob):
  if f.name=='prepare.py':continue
  text=f.read_text(encoding='utf8')
  if f.name in ['ballot_test.py','comparison.py','launch.py','render449.py','steps.py','verify.py']:
   text=text.replace('497','504').replace('Halftone','Towpath').replace('snapshot-64','snapshot-67').replace('storage-64','storage-67')
  if f.name=='host.py':text=text.replace('research-496/UX-Instinct-v2.18.30','research-503/UX-Instinct-v2.18.31').replace('e7023f72bc3ddfde4761568bdddf1a5b640278769a6c794464334de39c77c8a9','5b7d69f2c1692a5d45bd5b19c468590bd72cc62f4df36cfe09c7540f3babed05')
  if f.name=='inspect_builds.py':
   text=text.replace("research-494","research-496").replace('2b3717650058cf90ce5095f538c2cc41a6ec8745195d09a4a3d78b34027f3fd6','e7023f72bc3ddfde4761568bdddf1a5b640278769a6c794464334de39c77c8a9')
   text=text.replace("new.startswith(old)","new.replace(' Tab switch alone keeps the press. Send once only on a matching click. Cancel on pointercancel or outside release.','')==old").replace("'Never revive A.' not in old","'Tab switch alone' in new")
  if f.name=='launch.py':
   text=text.replace("'pcn'","'npc'").replace("'cnp'","'pcn'").replace("'pnc'","'cnp'").replace("'ncp'","'pnc'")
  Path(f.name).write_text(text,encoding='utf8')
for key in ['grips','selectors','allowed','failures']:
 Path(key+'.json').write_text('[]' if key=='allowed' else '{}')
for path,dest,file in [('496','prior','prior'),('503','fix','revised')]:
 folder=Path(dest);folder.mkdir(exist_ok=True)
 for name in ['route.py','library.json']:shutil.copyfile('../research-'+path+'/release/package/'+name,folder/name)
 event=subprocess.check_output([sys.executable,str(folder/'route.py'),'hook-inline'],input=json.dumps(dict(prompt=Path('brief.txt').read_text().strip())),encoding='utf8')
 hint=json.loads(event)['hookSpecificOutput']['additionalContext']
 print(len(hint))
 Path(file+'.txt').write_text(hint)
assert Path('revised.txt').read_text().replace(' Tab switch alone keeps the press. Send once only on a matching click. Cancel on pointercancel or outside release.','')==Path('prior.txt').read_text()

