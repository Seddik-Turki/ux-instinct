import json,pathlib
def load(k):return json.loads(pathlib.Path(k+'.results.json').read_text())
a,b=map(load,['original','placed'])
assert len(a)==len(b)==33 and set(a)==set(b)
for name,data in [('original',a),('placed',b)]:
 print(name,'collisions',sum(bool(v['collisions']) for v in data.values()),'text',sum(bool(v['text']) for v in data.values()),'both',sum(v['visible']==2 for v in data.values()))
 print([k for k,v in data.items() if v['collisions']])
for field in ['surface','angles','visible']:
 print(field,[k for k in a if a[k][field]!=b[k][field]])
for w in {k.split('.')[0] for k in a}:
 assert len({a[w+'.'+state]['surface'] for state in ['start','orbit','zoom']})==3,w
