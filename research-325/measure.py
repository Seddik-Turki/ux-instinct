from pathlib import Path
import json,sys,subprocess,concurrent.futures
n=sys.argv[1]
def run(args):
 for script,checks in args:
  subprocess.run([sys.executable,'-X','utf8',script+'.py',n],check=True)
  for path in checks:
   if not Path(path).exists():
    if script=='after_send':continue
    raise ValueError(path)
   d=json.loads(Path(path).read_text())
   if d.get('issue') or d.get('errors'):raise ValueError([path,d.get('issue'),d.get('errors')])
def names(folder,exts):return [folder+n+'.'+k for k in exts.split()]
primary=[('stale',names('','chat.json note.json saved.json')),('workflow',names('outputs/','offline peer')),('inside',names('outputs/','fit320 fit390 fit600 fit768 fit1280'))]
secondary=[('probe',names('conflicts/','chat.json note.json')),('choices',names('conflicts/','chat.choice note.choice')),('after_send',names('after_send/','keys.json browser.json'))]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
 for x in pool.map(run,[primary,secondary]):pass
