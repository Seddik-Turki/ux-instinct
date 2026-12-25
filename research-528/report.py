from contrast import *
assert ratio([0]*3,[255]*3)==21
assert ratio([118]*3,[255]*3)>4.5>ratio([119]*3,[255]*3)
counts={}
for n,run,m,arm,f,r in jobs():
 for w in [390,1280]:
  path=out/f'{n}-{f.stem}-{w}.json'
  if not path.exists():print('missing',path);continue
  data=read(path);assert data['source']==r['output']
  unique={}
  for x in data['rows']:
   i=x['i']
   if i not in unique or x.get('ratio',100)<unique[i].get('ratio',100):unique[i]=x
  tested=[x for x in unique.values() if 'ratio' in x]
  if not tested:print('empty',path);continue
  dim=[x for x in tested if x['ratio']<(3 if x['large'] else 4.5)]
  actions=[x for x in dim if x['action']]
  for group in ['all',arm,m, str(w),m+' '+arm]:
   c=counts.setdefault(group,Counter())
   c.update(views=1,candidates=len(unique),tested=len(tested),dim=len(dim),flagged=int(bool(dim)),weak=int(any(x['ratio']<3 for x in tested)),actions=int(bool(actions)))
for key,c in counts.items():print(key,*[c[k] for k in ['views','candidates','tested','dim','flagged','weak','actions']])
for n in [509,515]:
 d=read(Path(str(n)+'-patch.json'))
 a=Image.open(str(n)+'-before.png');b=Image.open(str(n)+'-after.png')
 changes=set()
 for x in d['after']:
  if str(x['i']) in d['edits']:
   assert x['ratio']>=4.5
   if a.crop(x['rect']).tobytes()!=b.crop(x['rect']).tobytes():changes.add(x['i'])
 assert len(changes)==len(d['edits'])
 print(n,len(changes),'pixel changes confirmed')
assert counts['all']['views']==72
Path('totals.json').write_text(json.dumps(counts,indent=2))
