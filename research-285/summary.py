from pathlib import Path
import csv,json,hashlib,itertools,sys
lab=Path(__file__).resolve().parent
get=lambda f:json.loads(f.read_text(encoding='utf8'))
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
pairs=list(itertools.product(['chat','notes'],repeat=2))
def extract(n,name):
 folder=lab.parent/f'research-{n}'
 f=folder/'outputs'/(name+'.html')
 meta=get(f.with_suffix('.json'))
 assert sha(f)==meta['output'] and meta['prompt']==get(folder/'freeze.json')['prompts'][meta['app']]
 for edit,close in pairs:
  if edit==close=='chat':p=f.with_suffix('.peer')
  else:p=lab/str(n)/(name+'.'+edit+'-'+close+'.json')
  if '--partial' in sys.argv and not p.exists():continue
  r=get(p)
  assert r['source']==meta['output'] and not r.get('issue') and not r['errors'],p
  assert r.get('editedFirst','chat')==edit and r.get('closedFirst','chat')==close
  assert r['setup'] and r['undo'] and r['redo'],p
  end=r['final']
  assert r['ok']==(r['accepted'] and r['next'] and r['clean'] and r['online'] and end['note'] and end['chat']=='Pine 826' and end['count']==1)
  yield dict(name=name,arm='control' if name.endswith('control') else str(n),editedFirst=edit,closedFirst=close,briefing=end['note'],copies=end['count'],draft=end['chat']=='Pine 826',clean=r['clean'],ok=r['ok'],source=r['source'])
if __name__=='__main__':
 rows=[r for n in [278,280] for f in sorted((lab.parent/f'research-{n}/outputs').glob('*.html')) if n==278 or f.stem.endswith('nudge') for r in extract(n,f.stem)]
 for a in ['control','278','280']:
  for e,c in pairs:
   g=[r for r in rows if (r['arm'],r['editedFirst'],r['closedFirst'])==(a,e,c)]
   if g:print(a,e,c,len(g),[sum(r[k] for r in g) for k in ('ok','briefing','copies','draft')])
 if '--partial' not in sys.argv:
  assert len(rows)==48 and len({r['source'] for r in rows})==12
  with open('matrix.csv','w',newline='') as f:
   w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
