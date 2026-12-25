"""Exercise a clean extracted package and a disposable project with a synthetic unrelated hook."""
from pathlib import Path
import subprocess,tempfile,zipfile,json,sys,time,statistics,hashlib,re
root=Path(__file__).resolve().parent
archive=Path(sys.argv[1]) if len(sys.argv)>1 else root/'UX-Instinct-v2.13.7.zip'
def call(file,*args,stdin=""):
 cp=subprocess.run([sys.executable,'-X','utf8',str(file),*map(str,args)],cwd=project,input=stdin,capture_output=True,encoding='utf8',timeout=15,check=True)
 return cp.stdout.strip()
def read(p):return json.loads(p.read_text(encoding='utf8'))
summary={'archive':hashlib.sha256(archive.read_bytes()).hexdigest(),'apps':{}}
with tempfile.TemporaryDirectory(prefix='UX Instinct ') as td:
 release=Path(td)/'release'
 project=Path(td)/'Sample UI'
 cfg=project/'.codex'
 cfg.mkdir(parents=True)
 hooks=cfg/'hooks.json'
 before={'hooks':{'UserPromptSubmit':[{'hooks':[{'type':'command','command':'fixture-only'}]}]}}
 hooks.write_text(json.dumps(before))
 with zipfile.ZipFile(archive) as z:z.extractall(release)
 install=release/'install.py'
 call(install,project)
 assert 'Already installed' in call(install,project)
 path=cfg/'ux-instinct/route.py'
 config=read(hooks)['hooks']['UserPromptSubmit']
 assert len(config)==2 and config[0]==before['hooks']['UserPromptSubmit'][0]
 cmd=config[1]['hooks'][0]['command']
 assert str(path) in cmd and sys.executable in cmd
 cases={}
 for n in [38,43,51]:cases.update(read(root.parent/f'research-{n}/briefs.json'))
 times=[]
 for name,q in [('private','Add DMs to the club roster.'),('offline','Build a group chat with a list of messages waiting to go out.'),('book','Give authors a workspace to write chapters.'),('parts','Make a WebGL vehicle explorer with a hierarchy of parts.')]:cases[name]=q
 for name,q in cases.items():
  t=time.perf_counter()
  raw=call(path,stdin=json.dumps({'prompt':q}))
  ms=round(1000*(time.perf_counter()-t),1);times.append(ms)
  event=json.loads(raw)['hookSpecificOutput']
  assert event['hookEventName']=='UserPromptSubmit'
  hint=event['additionalContext']
  assert q not in hint
  match=re.search(r'python "([^"]+)" checks ([a-z -]+)',hint)
  assert (project/match[1]).resolve()==path.resolve()
  args=match[2].strip().split()
  actual=call(path,'checks',*args)
  ids,portable=json.loads(call(release/'ux-instinct/scripts/route.py','preview',stdin=q))
  assert actual==portable and len(actual)<=1450 and len(ids)<=4
  assert 'Preview without saving' in actual if name in ('margin','liner','folio') else True
  expected={'private':'chat','offline':'outbox','book':'editor','parts':'selectiontree'}.get(name)
  if expected:assert expected in ids
  summary['apps'][name]=dict(ms=ms,ids=ids,chars=len(actual),hint=len(hint))
 for q in ['Write a backend message broker unit test','Create a static ad for a team messenger','Change only the color of a heading','Document a spreadsheet formula']:
  assert not call(path,stdin=json.dumps({'prompt':q})),q
 call(install,project,'--remove')
 assert read(hooks)==before and not path.exists()
 assert 'No managed installation found' in call(install,project,'--remove')
 call(install,project,'--inline')
 assert read(hooks)['hooks']['UserPromptSubmit'][1]['hooks'][0]['command'].endswith(' hook-inline')
 q=(root.parent/'research-442'/'brief.txt').read_text(encoding='utf8').strip()
 hint=json.loads(call(path,'hook-inline',stdin=json.dumps({'prompt':q})))['hookSpecificOutput']['additionalContext']
 assert hint==call(release/'ux-instinct/scripts/route.py','inline',stdin=q)
 assert len(hint)<=1450 and all(t in hint for t in ['Bind Send click directly','Avoid edge-on starts','IIFE','Local Undo only','postMessage','BOTH texts','Arrow keys'])
 assert not call(path,'hook-inline',stdin=json.dumps({'prompt':'Write a backend message broker unit test'}))
 summary['inline_sunyard_chars']=len(hint)
 (root/'sunyard.txt').write_text(hint,encoding='utf8')
 call(install,project,'--remove')
 assert read(hooks)==before and not path.exists()
 summary['median_ms']=statistics.median(times)
 summary['original_hook_restored']=True
 print('Pass',len(cases),'briefs and 4 exclusions, median',summary['median_ms'],'ms')
(root/(archive.stem+'-integration.json')).write_text(json.dumps(summary,indent=2))

















