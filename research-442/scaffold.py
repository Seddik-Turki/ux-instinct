from pathlib import Path
import shutil
prev=Path('../research-437')
def put(name,s):
 path=Path(name)
 if path.exists():raise FileExistsError(name)
 path.write_bytes(s.encode())
for name in 'adapter aggregate arrows assess ballot_test calibrate check common exercise frames identify437 inspect_builds motion natural preview preview_check probe publish_one render437 replays responsive review437 run score secondary send_paths steps survey verify vertical'.split():
 s=(prev/(name+'.py')).read_text(encoding='utf8').replace('437','442')
 s=s.replace('Shared Undo','Recovered drafts').replace('Programme','Proposal').replace('Introduction','Proposal').replace('introduction','proposal').replace('Side panel','Solar panel').replace('Wings','Sunyard')
 if name=='inspect_builds':
  s=s.replace('research-431/UX-Instinct-v2.18.13','research-436/UX-Instinct-v2.18.14').replace('new[:-103]==old[:-103] and len(new)==len(old)==1444 and new!=old',"len(old)==1444 and len(new)==1445 and 'Bind Send click directly' in new and 'Bind Send click' not in old")
 if name=='send_paths':
  s=s.replace("here.parent/'research-438'","here/'deliveries'").replace('Follow-up · ','')
  s=s.replace("row=dict(app=f.stem,", "row=dict(app=f.stem,delivered=bool(sent and r['reopen']['count']==1 and r['reopen']['value']=='Next 95'),")
 if name=='review437':
  a=s.index("task='");b=s.index("')",a)
  s=s[:a]+"""task='Open chat and type a draft. Use Restart with saved data if available, then try sending by click. Try Enter separately. After sending, type something new, Undo twice and Redo. In Replay tests, compare both send methods after reopening. Also try moving one solar panel while editing the other in Link tab."""+s[b:]
  a=s.index(' for m,label in follow.method_labels.items():')
  b=s.index(" (here/'visual",a)
  chunk=s[a:b]
  s=s[:a]+s[b:]
  s=s.replace(" tags=''"," tags=''"+chr(10)+chunk.rstrip())
 if name=='replays':s=s.replace('Left {','Panel 1 {').replace('Right {','Panel 2 {')
 if name=='steps':s=s.replace("p.click('#earlier')","p.click('#earlier')")
 put(name.replace('437','442')+'.py',s)
for k in ['child-storage.js','toolbar.js','peer.js','base.html','visual.js']:
 shutil.copyfile(prev/k,k)
for f in ['grips','selectors','failures']:put(f+'.json','{}')
for d in ['deliveries','pending','trials','survey','checks']:Path(d).mkdir(exist_ok=True)
s=Path('../research-438/paths_test.py').read_text(encoding='utf8').replace("home=Path(__file__).resolve().parent","home=Path(__file__).resolve().parent/'deliveries'").replace("sys.path.insert(0,str(home.parent/'research-437'))","")
put('paths_test.py',s)
for k in ['carry','grade441']:
 s=Path('../research-441/'+k+'.py').read_text(encoding='utf8').replace('base=Path(__file__).resolve().parent',"base=Path(__file__).resolve().parent/'pending'").replace("sys.path.insert(0,str(base.parent/'research-437'))","")
 put(k+'.py',s)
