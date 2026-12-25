from outcomes import *
import supplement,compare
from PIL import Image,ImageChops
def difference(a,b):
 x,y=[Image.open(out/(n+'.png')).convert('RGB') for n in (a,b)]
 assert x.size==y.size
 r,g,b=ImageChops.difference(x,y).split()
 return round(100*sum(ImageChops.lighter(ImageChops.lighter(r,g),b).histogram()[17:])/(x.width*x.height),3)
def status(values):
 return 'fail' if 'fail' in values else 'pass' if values and all(v=='pass' for v in values) else '?'
def table(records):
 data=collections.defaultdict(list)
 for d in records:
  for r in d['actions']:
   data[r['action']].append([status([r[w][i] for w in [390,1280]]) for i in [0,1]])
 html=''
 for k,v in data.items():
  valid=[x for x in v if '?' not in x]
  def wins(i):return str(sum(x[i]=='pass' for x in valid))+' / '+str(len(valid))
  html+=f'<tr><td>{k}</td><td>{wins(0)}</td><td>{wins(1)}</td></tr>'
 return html
def report():
 main()
 # Keep raw outcomes intact. Only definite, hash-verified startup failures are scored here.
 startup=read(root/'startup.json')
 for stem,item in startup.items():
  assert pilot.sha((out/(stem+'.html')).read_bytes())==item['digest']
  assert all(v['errors']==[item['error']] and not v['buttons'] for v in read(root/(stem+'-layout.json')).values())
 raw=list(csv.DictReader((root/'outcomes.csv').open()))
 for r in raw:
  for arm in ['control','skill']:
   if r['pair']+'-'+arm in startup:
    for w in ('390','1280'):
     assert r[arm+w]=='?'
     r[arm+w]='fail'
 with (root/'overall.csv').open('w',newline='') as h:
  writer=csv.DictWriter(h,fieldnames=list(raw[0]))
  writer.writeheader()
  writer.writerows(raw)
 records={}
 for row in raw:
  base=row['pair']
  app,model,rep=base.split('-')
  draft=app+'-'+pilot.draftmodel(app)+'-draft'
  d=records.setdefault(base,dict(title=f'{app.title()} · {model.title()} · Run {rep[1:]}',files={'draft':draft,'control':base+'-control','skill':base+'-skill'},actions=[],drift={}))
  d['actions'].append(dict(action=row['task'],source='primary',**{}))
  for w in (390,1280):
   d['actions'][-1][w]=[row[arm+str(w)] for arm in ['control','skill']]
 for base,d in records.items():
  for w in (390,1280):
   d['drift'][w]={arm:difference(d['files']['draft']+str(w),d['files'][arm]+str(w)) for arm in ['control','skill']}
 data=list(records.values())
 template=(root/'report.template.html').read_text(encoding='utf8')
 (root/'Results.html').write_text(template.replace('<h2>Inspect one pair',supplement.render(records)+compare.match()+'<h2>Inspect one pair').replace('__PAIRCOUNT__',str(len(data))).replace('__TOTALS__',table(data)).replace('__DATA__',json.dumps(data).replace('<',r'\u003c')),encoding='utf8')
 (root/'metrics.json').write_text(json.dumps(records,indent=2))
if __name__=='__main__':report()
