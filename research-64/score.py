from harness import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
rows=[]
for folder in [out,root/'revision']:
 for f in sorted(folder.glob('*.html')):
  meta=matches(f)
  rev=folder!=out
  load=lambda ext:read(f.with_suffix('.'+ext))
  for w,a in load('extended' if rev else 'results').items():
   assert not any(x.get('review') or x['errors'] for x in a.values())
   r=dict(app=meta['app'],model=meta['model'],setup='revised' if rev else meta['arm'],width=w,noOverflow=not a['initial']['overflow'])
   if r['app']=='proof':
    for k in ['accept','afterTyping']:
     for t in ['correct','undone','redone']:r[k+'_'+t]=a[k][t]
    r.update(twoRecipes=a['chapters']['both'],twoVersions=len(load('replay')['visible'])==2,previewSafe=a['concurrent']['unchanged'])
   else:
    p=a['pick'];fit=a['fit'];h=a['full'];v=a['test_config'] if rev else load('viewport')[w]
    r.update(pickAll=all(p[k] for k in ['whole','spread','resized']),fit=fit['larger'] and fit['nearCenter'],reset=fit['preserved'] and fit['pixelChange']==0,blur=a['interrupt']['stopped'],toggle=h['entered'] and h.get('toggleOff',False) and not h['outside'],dialFullscreen='dial' in v['active'].lower(),tapExit=load('touch')[w]['touch'].get('exited',False))
    if h['entered']:
     x=load('extended')[w]['held']
     r.update(held=x['entered'] and x['stayed'],composition=not v['composing'],alt=not v['modifier'],ime229=not x['ime229'],handled=not x['alreadyHandled'])
   print(f.name,w,[k for k,v in r.items() if v is False])
   r.update(promptSHA=meta['prompt'],outputSHA=meta['output'])
   rows.append(r)
assert len(rows)==20
with open('checks.csv','w',newline='') as c:
 writer=csv.DictWriter(c,fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
 writer.writeheader();writer.writerows(rows)
