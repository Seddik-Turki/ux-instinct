from review import *
import csv,collections
from PIL import Image,ImageChops,ImageStat
def evaluate(app,d):
 def case(k):
  v=d.get(k,{})
  return {} if v.get('errors') or 'unclear' in v else v
 def allof(v,*keys):
  if all(k in v for k in keys):return all(v[k] for k in keys)
 if app=='press':
  return {'Reopen chapters':case('durable').get('both'),'Disjoint edits':case('separate').get('both'),'Competing text in UI':case('collision').get('visibleBoth')}
 if app=='sound':
  s=case('search')
  return {'Private drafts after reopen':allof(case('drafts'),'private','return','booth','archive'),
          'All three hits':'count' in s and s['count']==3 if s else None,
          'Archive context':('archive' in s['channel'].lower() and s['context']==1) if s.get('channel') else None,
          'Return via visible button':s.get('restored',s.get('backButton')),
          'Refocus result':s.get('focusRestored',s.get('backButton'))}
 c=case('camera')
 moved=None
 if c.get('initial') and c['initial'][0] and 'orbit' in c:
  a,b=c['initial'],c['placed']
  moved=a[1:3]!=b[1:3] and a[3]!=b[3] and c['changed'] and b==c['orbit']
 return {'Orbit after editing':moved,'Camera reset keeps placement':c['after']==c['placed'] and c['samePixels'] if 'after' in c and moved else None,**{k:case(k).get('stable') for k in ['release','cancel','lost','blur']}}
def drift(a,b):
 with Image.open(a) as x, Image.open(b) as y:
  diff=ImageChops.difference(x.convert('RGB'),y.convert('RGB'))
  peak=diff.split()
  hist=ImageChops.lighter(ImageChops.lighter(*peak[:2]),peak[2]).histogram()
  return [round(sum(hist[17:])/sum(hist)*100,3),round(sum(ImageStat.Stat(diff).mean)/3,3)]
def report():
 rows=[]
 changes=[]
 for item in read(root/'plan.json'):
  if ' control ' not in item:continue
  n,m,_,rep=item.split()
  base=f'{n}-{m.split("-")[-1]}-r{rep}'
  stems=[n+'-'+pilot.draftmodel(n)+'-draft',base+'-control',base+'-skill']
  if not all((root/(s+'-actions.json')).exists() for s in stems):continue
  scores=[]
  for w in [390,1280]:
   files=[out/(s+str(w)+'.png') for s in stems]
   if all(f.exists() for f in files):
    changes.append([base,w,*drift(files[0],files[1]),*drift(files[0],files[2])])
   scores.extend(evaluate(n,read(root/(s+'-actions.json'))[str(w)]) for s in stems)
  for k,s in enumerate(stems):
   if (root/'corrections'/s/'start.json').exists():
    for v in [scores[k],scores[k+3]]:
     for label in v:v[label]=False
  for label in scores[0]:
   vals=[{True:'pass',False:'fail',None:'?'}[s[label]] for s in scores]
   def combine(i):
    a=vals[i::3]
    return 'fail' if 'fail' in a else '?' if '?' in a else 'pass'
   rows.append([base,label,*vals,combine(1),combine(2)])
 for name,head,data in [('outcomes','pair task draft390 control390 skill390 draft1280 control1280 skill1280 control skill',rows),('change','pair width control_pct control_MAE skill_pct skill_MAE',changes)]:
  with (root/(name+'.csv')).open('w',newline='',encoding='utf8') as f:
   wr=csv.writer(f)
   wr.writerow(head.split())
   wr.writerows(data)
 print(collections.Counter(tuple(r[-2:]) for r in rows))
 for row in rows:
  if '?' in row:print(row)
if __name__=='__main__':report()
