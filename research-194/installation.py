from cases import *
import zipfile,tempfile,subprocess,hashlib
archive=next(Path().glob('UX*.zip')).resolve()
def run(*args,prompt=None):
 return subprocess.run([sys.executable,'-X','utf8',*map(str,args)],cwd=work,input=json.dumps({'prompt':prompt}) if prompt else '',capture_output=True,check=True,encoding='utf8',timeout=15).stdout
summary={}
with tempfile.TemporaryDirectory(prefix='Translation tool ') as td:
 work=Path(td)/'Local writing test'
 work.mkdir()
 package=Path(td)/'Skill'
 with zipfile.ZipFile(archive) as z:z.extractall(package)
 for inline in (False,True):
  run(package/'install.py',work,*(['--inline'] if inline else []))
  cfg=work/'.codex/hooks.json'
  entry=json.loads(cfg.read_text())['hooks']['UserPromptSubmit'][0]['hooks'][0]['command']
  path=work/'.codex/ux-instinct/route.py'
  assert str(path) in entry and sys.executable in entry and entry.endswith(' hook-inline')==inline
  result={}
  for n in [189,191,193]:
   q=Path('../research-'+str(n)+'/brief.txt').read_text().strip()
   raw=run(path,*(['hook-inline'] if inline else []),prompt=q)
   h=json.loads(raw)['hookSpecificOutput']['additionalContext']
   if inline:
    expected=Path('revised.txt') if n==193 else Path('../research-'+str(n)+'/revised.txt')
    assert h==expected.read_text().strip(),n
   result[n]=dict(size=len(h),deferred='route.py' in h,sha=hashlib.sha256(h.encode()).hexdigest())
  summary['inline' if inline else 'default']=result
  run(package/'install.py',work,'--remove')
  assert not path.exists() and not cfg.exists()
Path('installation.json').write_text(json.dumps(summary,indent=2))
print('Passed both modes and removals')
