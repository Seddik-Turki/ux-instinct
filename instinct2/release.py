from pathlib import Path as P
import json,shutil,zipfile,importlib.util
from generate import jobs,prompt,route,verify
verify()
shutil.copytree('frozen','release',dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
for folder in ['package','ux-instinct/scripts']:
 p=P('release',folder,'route.py')
 s=p.read_text().replace('rework|closes?',r'delete|archive|rework|closes?')
 s=s.replace('removals?|deletions?|(?:remove|delete)',r'removals?|deletions?|(?:remove|delete) (?:actions?|controls?|buttons?)|(?:remove|delete)')
 s=s.replace(" if has(r'(?:no|without|disable|omit|exclude) (?:an? )?undo'",r""" if has(r'(?:batch|bulk) processing',text) and not has(r'selected (?:rows?|orders?|tickets?|items?|records?)|bulk (?:actions?|changes?|updates?)',text):
  if has(r'(?:overnight|scheduled|background) jobs?|processing (?:status|logs?|monitor|progress|history)|pipeline',text):
   hits=[x for x in hits if x[3]!='bulk']
 if has(r'(?:no|without|disable|omit|exclude) (?:an? )?undo'""")
 p.write_text(s)
 p=P('release',folder,'library.json')
 data=json.loads(p.read_text())
 for e in data:
  if e['id']=='bulk':
   e['pattern']=e['pattern'].replace('(?:status of )?',r'(?:(?:the )?(?:status|owner|priority|assignee|price|state) of )?')
  if e['id']=='undo':
   e['pattern']+=r'|reversible (?:deletion|removal)|(?:remove|delete) (?:actions?|buttons?|controls?) (?:for|on|to) (?:each |every |a )?(?:item|row|record|task|order)'
 p.write_text(json.dumps(data,indent=2)+'\n')
p=P('release/test_router.py')
s=p.read_text().replace(' def test_limits(self):',""" def test_indirect_language(self):
  for q,key in [('Add reversible deletion to the invoice list','undo'),('Add a remove action to each row in my cart','undo'),('Change the owner of many tasks together','bulk'),('Delete selected orders','bulk')]:
   self.assertIn(key,route.select(q)[0])
  self.assertNotIn('bulk',route.select('Implement a batch processing status page for overnight jobs')[0])
 def test_limits(self):""")
p.write_text(s)
spec=importlib.util.spec_from_file_location('latest','release/package/route.py')
latest=importlib.util.module_from_spec(spec);spec.loader.exec_module(latest)
count=0
for job,s in jobs():
 raw=prompt(job['app'])
 assert s==(latest.prepare(raw) if job['arm']=='skill' else raw)
 count+=1
print('Byte-identical benchmark inputs',count)
qs=json.loads(P('release/requests.json').read_text())
print('Changed catalog selections',[k for k,q in qs.items() if route.select(q)!=latest.select(q)])
with zipfile.ZipFile('UX-Instinct-v2.1.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in P('release').rglob('*'):
  if p.is_file() and '__pycache__' not in p.parts:z.write(p,p.relative_to('release'))
with zipfile.ZipFile('UX-Instinct-v2.1.zip') as z:
 assert z.testzip() is None
 assert all(z.read(x)==P('release',x).read_bytes() for x in z.namelist())
exec(P('routing.py').read_text(encoding='utf-8-sig').replace('from generate import route','route=latest').replace('routing.csv','routing-patched.csv'))

