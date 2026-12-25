from pathlib import Path
import shutil,subprocess,sys,json
old=Path('../research-495')
for glob in ['*.py','*.js','base.html']:
 for f in old.glob(glob):
  text=f.read_text(encoding='utf8')
  if f.name in ['ballot_test.py','comparison.py','launch.py','render449.py','steps.py','verify.py']:
   text=text.replace('495','497').replace('Switchboard','Halftone').replace('snapshot-63','snapshot-64').replace('storage-63','storage-64')
  if f.name=='host.py':text=text.replace('research-494/UX-Instinct-v2.18.29','research-496/UX-Instinct-v2.18.30')
  if f.name=='launch.py':text=text.replace("'ncp'","'pcn'").replace("'pnc'","'cnp'").replace("'npc'","'ncp'")
  Path(f.name).write_text(text,encoding='utf8')
for key in ['grips','selectors','allowed','failures']:
 Path(key+'.json').write_text('{}')
for path,dest,file in [('494','prior','prior'),('496','fix','revised')]:
 folder=Path(dest);folder.mkdir(exist_ok=True)
 for name in ['route.py','library.json']:shutil.copyfile('../research-'+path+'/release/package/'+name,folder/name)
 event=subprocess.check_output([sys.executable,str(folder/'route.py'),'hook-inline'],input=json.dumps(dict(prompt=Path('brief.txt').read_text().strip())),encoding='utf8')
 hint=json.loads(event)['hookSpecificOutput']['additionalContext']
 print(len(hint),hint[-195:])
 Path(file+'.txt').write_text(hint)
assert Path('revised.txt').read_text().startswith(Path('prior.txt').read_text()+' When clearing')

