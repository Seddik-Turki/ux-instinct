from assess import *
from deck import safe
import csv
from collections import Counter
from statistics import mean
verify()
labels=dict(camera='Shift-drag and wheel both changed image, then reset restored it',draft='Two distinct drafts restored',send='Shift+Enter, composition and single Enter send',attachment='File and text isolated across conversations',short='Composer and Send centers hit-test at 375 × 320',quote='Quoted ID and origin visible after round trip',fullscreen='F enters and exits native fullscreen',button='Visible control enters native fullscreen',cancel='Drag changes canvas, cancellation stops it, fresh drag works',reset='Camera reset restores original rendering after drag',numeric='Editing a number changes output without NaN or Infinity')
apps=list(cases)
groups={'Messaging':apps[:3],'3D':apps[3:6],'Silent selector':apps[6:]}
def counts(g):return Counter(i['status'] for x in g for i in x['items'])
def summary(title,g):
 a=[x for x in g if x['arm']=='alone'];b=[x for x in g if x['arm']=='skill']
 def score(x):return sum(q['status']=='supported' for q in x['items'])
 d=[score(x)-score(y) for x in b for y in a if all(x[k]==y[k] for k in ('app','model','rep'))]
 assert len(a)==len(b)==len(d)
 def span(v):return f"{counts(v)['supported']}/{4*len(v)} ({counts(v)['supported']/(4*len(v)):.1%})"
 return f"| {title} | {span(a)} | {span(b)} | {mean(d)*25:+.1f} | {sum(i>0 for i in d)} / {d.count(0)} / {sum(i<0 for i in d)} |"
def save(f,rows):
 with open(f,'w',encoding='utf-8-sig',newline='') as out:
  w=csv.DictWriter(out,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
 rows=[];details=[];builds=[]
 pairs=json.loads(read('pairs.json'))
 order={u:'AB'[n] for ids in pairs.values() for n,u in enumerate(ids)}
 for j in jobs():
  uid=j['id'];k=j['app']
  app=P('runs',uid+'.html').read_bytes()
  r,o,m=[json.loads(read(P(d,uid+'.json'))) for d in ('reviews','observed','runs')]
  assert digest(app)==m['sha']==r['sha'] and m['sent']==j['sent'] and digest(prompt(j).encode())==j['sent']
  assert r['prompt']==digest(task(checks[k],app.decode()).encode())
  assert o['app']==k and o['id']==uid
  meta=dict(id=uid,app=k,model=j['model'],rep=j['rep'],arm=j['arm'],side=order[uid])
  assert 'exercise' in o,uid
  tests=o['exercise']
  if k in apps[:3]:
   picker=json.loads(read('picker/'+uid+'.json'))
   tests['attachment']=picker['result']
   o['errors']=list(dict.fromkeys(o['errors']+picker['errors']))
   tests['quote']=json.loads(read('quote/'+uid+'.json'))
  if k in apps[3:6]:tests['camera']=json.loads(read('camera/'+uid+'.json'))
  assert len(tests)==(5 if k in apps[:6] else 1)
  probes=[dict(label=labels[n],signal=x['signal'],excerpt=x['proof']) for n,x in tests.items()]
  a=dict(**meta,items=r['results'],probes=probes,errors=o['errors'],wide=o['desktop']['overflow'],phone=o['phone']['overflow'])
  rows.append(a);c=counts([a])
  builds.append(dict(**meta,supported=c['supported'],uncertain=c['uncertain'],missing=c['missing'],topics=','.join(j['topics']),chars=j['chars'],input_tokens=m['usage']['input_tokens'],output_tokens=m['usage']['output_tokens'],calls=' '.join(m['calls']),errors=len(a['errors']),desktop_overflow=a['wide'],mobile_overflow=a['phone']))
  for n,x in enumerate(r['results']):details.append(dict(**meta,criterion=checks[k][n],**x))
 assert len(rows)==96 and len(details)==384
 save('checks.csv',details);save('builds.csv',builds)
 focus=[r for r in rows if r['app'] in apps[:6]]
 t=['| Group | Baseline | Selector enabled | Change (pp) | Wins / ties / losses |','|---|---:|---:|---:|---:|',summary('Six target apps',focus)]
 for m in models:t.append(summary(m,[r for r in focus if r['model']==m]))
 for n in range(1,4):t.append(summary('Repeat '+str(n),[r for r in focus if r['rep']==n]))
 for title,ks in groups.items():t.append(summary(title,[r for r in rows if r['app'] in ks]))
 for k in apps:t.append(summary(k,[r for r in rows if r['app']==k]))
 t.append(summary('All eight',rows))
 print('\n'.join(t))
 out="""# UX Instinct 2.4 · Frozen trial results

[Blind deck](Compare.html) · [Evidence by build](Review.html) · [Protocol](METHOD.md)

## What the code reviewer found

Each build has four criteria. The numerator is the count that an independent session of GPT-6.2 Astra marked supported after reading the source. Uncertain cases are included in the denominator. Wins compare supported counts within pairs, from the selector arm’s perspective. Human votes are separate. These numbers estimate implementation coverage and do not establish complete task success.

Model and repeat rows cover only the six target apps. Allot and Portion had byte-identical prompts across conditions. Differences there reflect generation and scoring variability.

"""+'\n'.join(t)+'\n\n'
 for arm in ['alone','skill']:
  g=[x for x in focus if x['arm']==arm]; c=counts(g);b=[r for r in builds if r['arm']==arm and r['app'] in apps[:6]]
  out+=f"- {arm.title()} on target apps had {c['supported']} supported, {c['missing']} missing and {c['uncertain']} uncertain. Mean generated output was {mean(x['output_tokens'] for x in b):,.0f} tokens. Mean automatic guidance was {mean(x['chars'] for x in b):,.0f} characters.\n"
 diag=[]
 out+="""
## Browser observations

Each cell counts detections / attempts. The final column gives inconclusive attempts out of that denominator in baseline / selector order. These probes are narrower than the rubric. A failed detection can reflect UI wording or an unsupported automation path. Use the evidence explorer to review individual outcomes.

| Probe | Baseline | Selector | Inconclusive |
|---|---:|---:|---:|
"""
 for k,title in labels.items():
  item={'probe':title}
  for arm in ['alone','skill']:
   c=Counter(p['signal'] for x in rows if x['arm']==arm for p in x['probes'] if p['label']==title)
   item.update({arm+'_yes':c[True],arm+'_no':c[False],arm+'_unknown':c[None]})
  diag.append(item)
  total=18 if k!='numeric' else 12
  for arm in ['alone','skill']:assert sum(item[arm+'_'+t] for t in ['yes','no','unknown'])==total
  out+=f"| {title} | {item['alone_yes']}/{total} | {item['skill_yes']}/{total} | {item['alone_unknown']} / {item['skill_unknown']} |\n"
 save('diagnostics.csv',diag)
 out+='\n'
 for arm in ['alone','skill']:
  g=[x for x in rows if x['arm']==arm]
  out+=f"- {arm.title()} across all eight apps had {sum(bool(x['errors']) for x in g)} builds with an uncaught browser error during inspection and {sum(x['phone']>2 for x in g)} with more than two pixels of document overflow at phone width.\n"
 print(out.split('## Browser observations')[1])
 print(Counter(x['calls'] for x in builds))
 P('Results.md').write_text(out,encoding='utf8')
 html=read('metrics.html').replace('__DATA__',safe(rows)).replace('__QUESTIONS__',safe(checks))
 html=html.replace('Both models','Both models').replace('This page discloses conditions.','This page discloses conditions. Allot and Portion use identical prompts in both arms.').replace('Page errors across both runs','Page errors')
 P('Review.html').write_text(html,encoding='utf8')
if __name__=='__main__':main()

