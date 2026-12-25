from assess import *
from collections import Counter,defaultdict
from statistics import mean,median
import csv
verify()
def save(file,rows):
 with open(file,'w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]))
  w.writeheader();w.writerows(rows)
def counts(g):return tuple(sum(x[t] for x in g) for t in ['supported','uncertain','missing'])
def span(g):
 good,u,bad=counts(g)
 return f'{good}/{good+u+bad} ({good/(good+u+bad):.1%})'
def summary(title,g):
 a=[x for x in g if x['arm']=='alone'];b=[x for x in g if x['arm']=='skill']
 d=[(x['supported']-y['supported']) for x in b for y in a if all(x[k]==y[k] for k in ['app','model','rep'])]
 assert len(a)==len(b)==len(d)
 wins=sum(i>0 for i in d);ties=d.count(0);loss=len(d)-wins-ties
 return f'| {title} | {span(a)} | {span(b)} | {mean(d)*25:+.1f} | {wins} / {ties} / {loss} |'
def run():
 z=json.loads(read('pairs.json'))
 assert len(z)==72
 key={uid:('AB'[i],k) for k,v in z.items() for i,uid in enumerate(v)}
 assert len(key)==144
 results=[];evidence=[];obs=[]
 for j in jobs():
  uid=j['id']
  a,pk=key[uid]
  assert pk=='|'.join(map(str,[j['app'],j['model'],j['rep']]))
  if not all(P(d,uid+'.json').exists() for d in ('runs','observed','reviews')):
   if '--partial' in sys.argv:continue
   raise ValueError(uid)
  src=read('runs/'+uid+'.html')
  raw=json.loads(read(P('runs',uid+'.json')))
  rev=json.loads(read(P('reviews',uid+'.json')))
  o=json.loads(read(P('observed',uid+'.json')))
  assert raw['sent']==j['sent'] and raw['sha']==rev['sha']==digest(P('runs',uid+'.html').read_bytes())
  assert rev['prompt']==digest(task(checks[j['app']],P('runs',uid+'.html').read_bytes().decode('utf8')).encode())
  assert o['app']==j['app'] and o['id']==uid
  c=Counter(x['status'] for x in rev['results'])
  assert c.total()==4
  info={k:j[k] for k in ('app','model','rep','arm','id')}
  info.update(side=a)
  results.append(dict(**info,supported=c['supported'],uncertain=c['uncertain'],missing=c['missing'],topics=' '.join(j['topics']),chars=j['chars'],output=raw['usage']['output_tokens'],input=raw['usage']['input_tokens'],steps=' '.join(raw['calls']),desktop=len(o['desktop']['text']),phone=len(o['phone']['text']),wide=o['desktop']['overflow'],narrow=o['phone']['overflow'],errors=len(o['errors'])))
  for n,x in enumerate(rev['results']):
   evidence.append(dict(**info,check=n+1,criterion=checks[j['app']][n],**x))
  obs.append(dict(**info,desktop=o['desktop']['overflow'],phone=o['phone']['overflow'],errors=' | '.join(o['errors']),diagnostic=o.get('exercise',{}).get('signal','inconclusive'),excerpt=o.get('exercise',{}).get('proof',o.get('incomplete',''))))
 print(len(results),'reviewed')
 if '--partial' in sys.argv:
  print(Counter((r['app'],r['arm']) for r in results));return
 assert len(results)==144 and len(evidence)==576
 save('builds.csv',results);save('checks.csv',evidence);save('runtime.csv',obs)
 table=['| Group | Alone | With skill | Change (pp) | Wins / ties / losses |','|---|---:|---:|---:|---:|']
 table.append(summary('All',results))
 for k in [*models,*cases]:
  table.append(summary(k,[x for x in results if k in [x['app'],x['model']]]))
 for n in range(1,4):table.append(summary('Repeat '+str(n),[x for x in results if x['rep']==n]))
 det=[]
 for k in cases:
  for n,q in enumerate(checks[k]):
   row={'app':k,'check':n+1,'criterion':q}
   for arm in ['alone','skill']:
    ratings=Counter(r['status'] for r in evidence if r['app']==k and r['arm']==arm and r['check']==n+1)
    for status in ['supported','missing','uncertain']:row[arm+'_'+status]=ratings[status]
   row['delta']=row['skill_supported']-row['alone_supported']
   det.append(row)
 save('breakdown.csv',det)
 print('\n'.join(table))
 report="""# UX Instinct v2.3 · Implementation review

[Blind A/B review](Compare.html) · [Scenario checks](holdout.md) · [Per-check evidence](checks.csv) · [Browser observations](runtime.csv) · [Activation](activation.csv)

**Spoilers below.** These are automated estimates of support in the generated code. User votes and actual end-to-end task success are separate measurements. An uncertain assessment earns no support credit and appears separately in the data. No manual preference has been inferred.

Each row compares matched builds. Each build has four equally weighted criteria. Each app has six pairs. The last column counts pairs where the skill build has more, equal or fewer supported criteria. Percentage points measure the difference in support rates.

"""+'\n'.join(table)+'\n\n## Evidence and cost\n\n'
 for arm in ['alone','skill']:
  g=[r for r in results if r['arm']==arm]
  good,u,miss=counts(g)
  report+=f"- {arm.title()} had {good} supported, {miss} missing and {u} uncertain. Mean output was {mean(r['output'] for r in g):,.0f} tokens. Mean injected guidance was {mean(r['chars'] for r in g):,.0f} characters. {sum(r['errors']>0 for r in g)} builds logged page errors during inspection. {sum(r['narrow']>2 for r in g)} exceeded the 375 px viewport by more than two CSS pixels.\n"
 report+="""
The input counts in builds.csv include Codex runtime context and caching. Guidance length is measured directly on the text injected by the hook. Generation and grading ran in separate ephemeral sessions. The sole code reviewer model was GPT-6.2 Astra. This may favor its own coding style. The rubric, individual files and reviewer reasoning are available for checking specific disagreements. Repeats share prompts and model families. Treat differences as descriptive.

## Checks with the largest changes

"""
 for r in sorted(det,key=lambda x:x['delta'],reverse=True)[:6]:
  report+=f"- **{r['app']} {r['check']}** · {r['alone_supported']}/6 → {r['skill_supported']}/6. {r['criterion']}\n"
 report+='\n## Checks with the least support in the skill arm\n\n'
 for r in sorted(det,key=lambda x:(x['skill_supported'],x['delta']))[:6]:
  report+=f"- **{r['app']} {r['check']}** · {r['alone_supported']}/6 → {r['skill_supported']}/6. {r['criterion']}\n"
 report+='\nSee [the protocol and limitations](METHOD.md) before interpreting the table. The generated applications and the reviewers received different inputs. No labels were sent to the reviewers.\n'
 P('Results.md').write_text(report,encoding='utf8')
 print(Counter(x['steps'] for x in results))
 print('unresolved',[(x['app'],x['id']) for x in obs if x['diagnostic']=='inconclusive'])
if __name__=='__main__':run()
