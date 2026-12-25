from trial import *
import csv,os,shlex
verify()
auth=json.loads(read('author.json'))
assert {r['name']:r['brief']+'\n\n'+r['data'] for r in auth['data']}==cases
zipped=P('UX-Instinct-v2.4.zip')
assert zipped.stat().st_mtime<P('author.json').stat().st_mtime<P('lock.json').stat().st_mtime
byid={j['id']:j for j in jobs()}
assert len(byid)==96
pairs=json.loads(read('pairs.json'))
assert len(pairs)==48 and sorted(byid)==sorted(i for pair in pairs.values() for i in pair)
for key,pair in pairs.items():
 assert {byid[i]['arm'] for i in pair}=={'alone','skill'}
 assert all('|'.join(str(byid[i][col]) for col in ['app','model','rep'])==key for i in pair)
rows=[]
with tempfile.TemporaryDirectory() as d:
 dest=P(d,'project');dest.mkdir()
 with zipfile.ZipFile(zipped) as z:
  assert z.testzip() is None
  for f in z.namelist():assert z.read(f)==P('release',f).read_bytes()
  z.extractall(d)
 subprocess.run([sys.executable,'install.py',str(dest)],cwd=d,check=True)
 cmd=json.loads(read(dest/'.codex/hooks.json'))['hooks']['UserPromptSubmit'][0]['hooks'][0]['command']
 for k,q in cases.items():
  for kind,raw in [('brief only',q.splitlines()[0]),('sent input',wrapper+q)]:
   c=subprocess.run(cmd if os.name=='nt' else shlex.split(cmd),cwd=dest,input=json.dumps({'prompt':raw}),text=True,encoding='utf8',capture_output=True,check=True)
   extra=json.loads(c.stdout or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
   ids,body=route.select(raw)
   assert body==extra and len(ids)<=4 and len(extra)<=1450
   rows.append([k,kind,','.join(ids),len(extra),extra])
   if kind=='sent input':
    for j in byid.values():
     if j['app']==k:
      expected=(extra+'\n\n' if extra and j['arm']=='skill' else '')+raw
      assert expected==prompt(j) and digest(expected.encode())==j['sent']
 subprocess.run([sys.executable,'install.py',str(dest),'--remove'],cwd=d,check=True)
with open('activation.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows([['app','input','topics','chars','guidance']]+rows)
print([r[:4] for r in rows])
print('verified',len(byid),'prompts')

