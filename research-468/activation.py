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
 for q,keys,expected in cases:
  hint=json.loads(run(route,'hook',stdin=json.dumps(dict(prompt=q))))['hookSpecificOutput']['additionalContext']
  args=re.search(r'route\.py" checks ([a-z -]+)',hint)[1].split()
  assert args==keys,(q,args)
  body=run(route,'checks',*args).strip()
  assert expected in body and len(body)<=1450,(q,len(body))
  evidence['cases'].append(dict(q=q,keys=keys,expected=expected,characters=len(body)))
print(evidence)
Path('activation.json').write_text(json.dumps(evidence,indent=2))





