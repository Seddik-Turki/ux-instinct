from pathlib import Path
import json

def edit(name,a,b):
 p=Path(name+'.py')
 s=p.read_text(encoding="utf8")
 assert s.count(a)==1,(name,a)
 p.write_text(s.replace(a,b),encoding="utf8")

n='show1-sol-control'
why="Identifier 'top' has already been declared"
assert all(v['errors']==[why] for v in json.loads(Path('survey/'+n+'.json').read_text()).values())
Path('failures.json').write_text(json.dumps({n:why}))
edit('review437',' result={}',''' result={}
 if f.stem in read(here/'failures.json'):
  matches(f)
  keys=[m+'.'+u+'.'+k for m in modes for u in ['undo','wait'] for k in steps]
  keys.extend(m+'.'+k for m in replays.labels for k in (groups|replays.seqs)[m])
  return {k:(here/'survey'/(f.stem+'.1280.jpg') if k.endswith('.start') else None,'Startup error at all three widths. This action could not be tested.') for k in keys}''')
edit('verify','assert len(rows)==36 and all(r[\'eligible\'] for r in rows)',"""failures=read(here/'failures.json')
assert set(cfg).isdisjoint(failures) and len(cfg)+len(failures)==12
assert len(rows)==3*len(cfg) and all(rows)
for n,err in failures.items():
 assert all(v['errors']==[err] for v in read(here/'survey'/(n+'.json')).values())""")
edit('aggregate','if len(rows)==12:',"""if len(rows)+len(read(here/'failures.json'))==12:""")
edit('steps','     t=show(z,',"""     broken=f.stem in read(here/'failures.json')
     z.evaluate('window.testOnly=85')
     if not broken:
      t=show(z,""")
edit('steps',"     p.keyboard.insert_text","      p.keyboard.insert_text")
edit('steps'," and 'Keep 85.' in val(t)"," and z.evaluate('window.testOnly===85')")
edit('steps',"     assert 'Keep 85.' in val(t)","     if not broken:assert 'Keep 85.' in val(t)")
edit('steps',"     assert 'Keep 85.' not in val(show(w,f.stem,'label'))","     assert w.evaluate('window.testOnly===undefined')\n     if not broken:assert 'Keep 85.' not in val(show(w,f.stem,'label'))")
edit('steps','    if width==1280:',"""    assert p.locator('.goFull').count()==2 and p.locator('.openAlone').all_text_contents()==['New tab','New tab']
    if width==1280:""")
edit('steps','   for err in errors:',"""   if url.endswith('/Review') and recordsForTrial(p := p) in failures:
    errors=[err for err in errors if not err.splitlines()[0].endswith(failures[recordsForTrial(p)])]
   for err in errors:""".replace('recordsForTrial(p := p)', 'recordsForTrial(p)'))
edit('steps','results=[]',"""def recordsForTrial(p):
 return p.evaluate("records[index].id.replace('undo437-','')+'-control'")
results=[]""")

