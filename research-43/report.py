from outcomes import *
import details

from PIL import Image,ImageChops
def difference(a,b):
 x,y=[Image.open(out/(n+'.png')).convert('RGB') for n in (a,b)]
 assert x.size==y.size
 r,g,b=ImageChops.difference(x,y).split()
 return round(100*sum(ImageChops.lighter(ImageChops.lighter(r,g),b).histogram()[17:])/(x.width*x.height),3)
def status(values):
 values=[v for v in values if v!="n/a"]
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
 details.collect()
 records={}
 for row in csv.DictReader((root/'outcomes.csv').open()):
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
 (root/'Results.tmp').write_text(template.replace('__PAIRCOUNT__',str(len(data))).replace('__TOTALS__',table(data)).replace('__DATA__',json.dumps(data).replace('<',r'\u003c')),encoding='utf8')
 (root/'Results.tmp').replace(root/'Results.html')
 (root/'metrics.json').write_text(json.dumps(records,indent=2))
if __name__=='__main__':report()
