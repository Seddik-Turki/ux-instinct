from generate import *
import base64,csv,statistics,tiktoken
modes=['alone','v1','v2','v3','latest']
def get(tag):
 r=json.loads(Path('results',tag+'.json').read_text())
 assert len(r['checks'])==9
 r['n']=sum(r['checks'].values())
 r['img']='data:image/png;base64,'+base64.b64encode(Path('shots',tag+'.png').read_bytes()).decode()
 return r
enc=tiktoken.get_encoding('o200k_base')
D={k+'-original':get(k+'-original') for k in cases}
rows=[];series={}
for k,m,h in itertools.product(cases,models,hosts):
 counts=[]
 for mode in modes:
  v=('v4' if k=='viewer' else 'v2' if k in ['chat','editor'] else 'v3') if mode=='latest' else ('v2' if mode=='v3' and k in ['chat','editor'] else mode)
  tag='-'.join([k,m,h,v])
  if tag not in D:
   r=D[tag]=get(tag)
   a=json.loads(Path('runs',tag+'.json').read_text())
   s=msg(k,h,v);raw=msg(k,h,'alone')
   assert sha(s)==a['sent'] and sha(raw)==a['raw'] and sha(Path('runs',tag+'.js').read_bytes().decode())==a['answer']
   extra=enc.encode(s[:len(s)-len(raw)])
   r['extra']=len(extra);r['topics']=a['topics']
   rows.append([tag,r['n'],len(extra),a['usage']['input_tokens'],a['usage']['output_tokens'],','.join(a['topics']),' | '.join(r['errors']),', '.join(x for x,y in r['checks'].items() if not y)])
  if mode=='latest':assert msg(k,h,'v4')==msg(k,h,v)
  counts.append(D[tag]['n'])
 series[k,m,h]=counts
with open('scores.csv','w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['build','of_9','prefix_o200k','input','output','cards','errors','missed']);w.writerows(rows)
for g in ['all',*cases,*models,*hosts]:
 sub=[s for j,s in series.items() if g=='all' or g in j]
 print(g,[sum(v) for v in zip(*sub)],9*len(sub))
print('pairs',[(k,v) for k,v in series.items()])
print('prefix',[D[k+'-sol-frontend-'+('v4' if k=='viewer' else 'v2' if k in ['chat','editor'] else 'v3')]['extra'] for k in cases])
print('errors',[(x[0],x[6][:55]) for x in rows if x[6]])
Path('Compare.html').write_text(Path('template.html').read_text(encoding='utf-8-sig').replace('DATAHERE',json.dumps(D)),encoding='utf8')

