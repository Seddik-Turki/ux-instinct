from generate import *
import csv,statistics,tiktoken,collections
sys.path.insert(0,'release/package')
import route
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
enc=tiktoken.get_encoding('o200k_base')
size=lambda x:len(enc.encode(x))
modes=['bare','routed','bare2','routed2']
rows=[]
assert read('fixtures.json')==json.loads(json.dumps(cases))
assert len(cases)==50
for k,c in cases.items():
 msg=prompt(c)
 ids,body=route.select(msg)
 assert ids==[k]
 for m in modes:
  f=Path('runs')/m/k
  if not (Path('checked')/m/(k+'.json')).exists():continue
  j=read(f.with_suffix('.json'))
  s=read(Path('checked')/m/(k+'.json'))
  guided=m.startswith('routed')
  assert j['topic']==k and j['model']==model and j['mode']==m
  assert j['request']==sha(msg) and j['sent']==sha(route.prepare(msg) if guided else msg)
  assert j['answer']==s['answer']==sha(f.with_suffix('.js').read_text(encoding='utf8'))
  assert len(s['tests'])==3
  u=j['usage']
  vals=[int(t['ok']) for t in s['tests']]
  rows.append(dict(topic=k,arm=m,feature=vals[0],behavior=vals[1],boundary=vals[2],passed=sum(vals),complete=int(all(vals)),guide=size(body) if guided else 0,input=u['input_tokens'],output=u['output_tokens'],cached=u['cached_input_tokens'],total=u['input_tokens']+u['output_tokens'],seconds=j['seconds'],browser=s['browser']))
print(len(rows))
def tot(a,key):return sum(x[key] for x in a)
def mean(a,key):return round(tot(a,key)/len(a),1)
for m in modes:
 a=[r for r in rows if r['arm']==m]
 if a:print(m,[tot(a,x) for x in ['feature','behavior','boundary','passed','complete']],mean(a,'guide'),mean(a,'total'),[x['topic'] for x in a if x['feature']==0])
if len(rows)<200:sys.exit()
assert len(set(r['browser'] for r in rows))==1
with open('scores.csv','w',newline='') as fp:
 w=csv.DictWriter(fp,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
summ=['# Browser results','','The primary table uses corrected probes for both rounds. All 200 request, injected prompt and answer hashes match. Each topic had one request repeated twice per arm. Each script faced three isolated tests.','','| Arm | Builds | Feature | Behavior | Boundary | Total checks | Perfect builds | Mean guidance | Mean input | Mean output | Mean total |','|---|---|---|---|---|---|---|---|---|---|---|']
for m in modes+['bare pooled','routed pooled']:
 a=[r for r in rows if (r['arm']==m if ' ' not in m else r['arm'].startswith(m.split()[0]))]
 summ.append('| '+' | '.join(map(str,[m,len(a),*[tot(a,x) for x in ['feature','behavior','boundary','passed','complete']],*[mean(a,x) for x in ['guide','input','output','total']]]))+' |')
print('\n'.join(summ[-2:]))
diff=[]
summ+=['','## Per topic','','Each score is out of six. The final column identifies missed probes in the guided builds. See fixtures.json for exact requests and assertions.','','| Topic | Bare | Routed | Guidance tokens | Guided misses |','|---|---|---|---|---|']
records=[]
for k in cases:
 a=[r for r in rows if r['topic']==k]
 b=a[::2];r=a[1::2]
 scores=[tot(x,'passed') for x in [b,r]]
 diff.append(scores[1]-scores[0])
 misses=', '.join(str(i+1)+' '+key for i,item in enumerate(r) for key in ['feature','behavior','boundary'] if not item[key])
 summ.append(f"| {k} | {scores[0]} | {scores[1]} | {r[0]['guide']} | {misses} |")
 records.append([k,*scores,r[0]['guide'],misses])
summ+=['',f"Improved {sum(x>0 for x in diff)}, tied {diff.count(0)}, declined {sum(x<0 for x in diff)}. All six guided checks passed on {sum(r[2]==6 for r in records)} topics.",'']
print(summ[-2]);print([r for r in records if r[-1]])
summ+=['## Original round-one scoring','','The frozen tests initially clicked blank list space in some autocomplete builds, tried to click a skip link before focusing it and treated arbitrary HTML IDs as JavaScript parameter names. The corrected runner clicks nested actions, focuses the skip link first and restricts assertion variables to fixture-style IDs. Original records remain in scores/. No generated scripts changed.','']
for m in modes[:2]:
 first=[read(Path('scores')/m/(k+'.json')) for k in cases]
 summ.append(m+' originally passed '+str(sum(t['ok'] for s in first for t in s['tests']))+'/150.\n')
summ+=['## Costs','',f"Core and all 50 cards together measure {size(route.CORE+chr(10)+chr(10).join(e['text'] for e in route.library()))} tokens. Selected requests measure {min(r[3] for r in records)} to {max(r[3] for r in records)}. Guidance is estimated with o200k_base. Total usage sums reported input and output, counting cached input once. We did not send the whole library as a separate treatment.",'']
Path('RESULTS.md').write_text('\n'.join(summ),encoding='utf8')
sources=read('sources.json')
assert [s[0] for s in sources]==list(cases)
catalog=['# UX Instinct · 50 interaction topics','','Each entry pairs a public issue or proposal with a related standard, pattern or API. These are examples of friction and design context. A report can be resolved, disputed or specific to one platform. Some conventions are optional. The guidance is our synthesis, not a claim that a standard requires every detail.','']
friction=Path('friction.txt').read_text(encoding='utf-8-sig').splitlines()
assert len(friction)==50
for (k,url,std),entry,problem in zip(sources,route.library(),friction):
 catalog+=['## '+k,'',problem,'',entry['text'],'',f"[{url.split('/')[3]}/{url.split('/')[4]} #{url.split('/')[-1]}]({url}) · [Related guidance]({std})",'','Browser exercise — '+cases[k]['task'],'']
Path('release/SOURCES.md').write_text('\n'.join(catalog),encoding='utf8')
Path('Report.html').write_text(Path('template.html').read_text(encoding='utf-8-sig').replace('ROWS_HERE',json.dumps(records)).replace('LINKS_HERE',json.dumps(sources)).replace('DETAILS_HERE',json.dumps([e['text'] for e in route.library()])),encoding='utf8')
