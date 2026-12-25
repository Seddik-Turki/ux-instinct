from measure import *
assert json.loads(json.dumps(sign()))==read(root/'freeze.json')
assert sha((root/'candidate.md').read_bytes())=='6432f657942626b65b897be6139f6574fdc49cc5c90031390edf698a360dcedd'
rows=[];cross=[]
def flags(d):
 if d.get('errors') or d.get('review'):raise ValueError(d)
for folder in [out,root/'revision']:
 for f in sorted(folder.glob('*.html')):
  meta=matches(f)
  load=lambda ext:read(f.with_suffix('.'+ext))
  if not f.with_suffix('.offline').exists():continue
  base=dict(model=meta['model'],condition=meta['arm'] if folder==out else 'revised')
  a=load('interleave')['duplicate'];b=load('extra')['collision'];c=load('extra')['duplicate']
  for v in [a,b,c]:flags(v)
  cross.append(dict(**base,shared=a['shared'],simple=c.get('safe'),scheduled=b.get('safe'),props=a.get('final',{}).get('one'),sound=a.get('soundAfter',{}).get('two'),safe=a.get('safe')))
  print(base,cross[-1])
  for w,d in load('results').items():
   q=load('offline')[w]
   for v in [q,*d.values()]:flags(v)
   k=d['keyboard'];n=d['newer'];du=d['duplicate']
   result=dict(**base,width=w,overflow=d['initial']['overflow'],enter=k['enter'],line=k['line'],ime=k['ime'],intentional=d['deliberate'].get('twice'),shared=du['shared'],simple=du.get('safe'),newerDraft=n.get('preserved'),oldSent=n.get('sent'),updated=n.get('updated'),queued=q['submitted'] and bool(re.search('queued|pending|waiting',q['sent']['summary'],re.I)),once=q['once'],otherDraft=q['retained'],statusCleared=not re.search('queued|pending|waiting',q['after']['summary'],re.I),prompt=meta['prompt'],output=meta['output'])
   print(w,[k for k,v in result.items() if v is False],q['after']['summary'][:90] if not result['statusCleared'] else '')
   rows.append(result)
for name,data in [('checks.csv',rows),('tabs.csv',cross)]:
 with open(name,'w',newline='') as c:
  writer=csv.DictWriter(c,fieldnames=data[0]);writer.writeheader();writer.writerows(data)
print(len(rows),'width checks',len(cross),'cross-tab checks')
