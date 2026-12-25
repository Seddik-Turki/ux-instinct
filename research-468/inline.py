from pathlib import Path
import subprocess,sys,tempfile,json,zipfile,re,hashlib
archive=next(Path('.').glob('UX-*.zip'))
evidence={'sha':hashlib.sha256(archive.read_bytes()).hexdigest(),'cases':[]}
cases=[('Build a 3D model viewer with orbit and annotations.', ['media','--scene'], 'full boxes'),('Build a team chat app.', ['chat'],'IME replacement'),('Build a document editor.', ['editor'],'reopen twice'),('Let users drag objects around a 3D scene.', ['media','manipulation','--scene'],'Move 1 px')]
with tempfile.TemporaryDirectory() as d:
 project=Path(d)/'app';project.mkdir()
 package=Path(d)/'release'
 with zipfile.ZipFile(archive) as z:z.extractall(package)
 def run(*cmd,stdin=''):
  return subprocess.check_output([sys.executable,'-X','utf8',*cmd],cwd=project,input=stdin,encoding='utf8')
 run(package/'install.py',project)
 route=project/'.codex/ux-instinct/route.py'

 for study in (414,449,462):
  msg=Path(f'../research-{study}/brief.txt').read_text().strip()
  for suffix in ('',' No zoom.',' Keep page scrolling.', ' Fixed scale.'):
   hint=json.loads(run(route,'hook-inline',stdin=json.dumps(dict(prompt=msg+suffix))))['hookSpecificOutput']['additionalContext']
   assert len(hint)<=1450 and ('wheel zoom' in hint)==(not suffix),hint
   assert all(t in hint for t in ['Arrow keys','Keep later edits','Test tab content','Restore text editions','Escape','Separate orbit.'])
   evidence['cases'].append([study,suffix,len(hint),'wheel zoom' in hint])
print(evidence)
Path('inline.json').write_text(json.dumps(evidence,indent=2))


