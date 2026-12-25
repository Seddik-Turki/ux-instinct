import itertools,json,sys
from cases import load,Path
from collections import Counter
prompts=[Path('../research-'+str(n)+'/brief.txt').read_text() for n in [234,226,219,212,206]]
features=['Edit quantities.','Allow manual reordering of cues using drag handles.','Show an outbox with delivery status.','Include prior versions of the brief.']
def cases():
 for i,p in enumerate(prompts):
  for bits in itertools.product([0,1],repeat=len(features)):
   yield i,''.join(map(str,bits)),p+' '+' '.join(f for f,v in zip(features,bits) if v)
if __name__=='__main__':
 for n in sys.argv[1:]:
  mod=load(n)
  rows=[]
  for i,bits,q in cases():
   h=mod.guidance(q,True)
   if n!='228':assert len(h)<=1450,(i,bits,len(h))
   rows.append(dict(i=i,bits=bits,hint=h,ids=mod.plan(q)[0],chars=len(h),undo='Scope undo' in h,enqueue='Clear on enqueue' in h,retire='retired inputs' in h,queued='Queue once' in h,frame='one titled srcdoc iframe' in h,parse='scripts parse' in h))
  Path('pressure-'+n+'.json').write_text(json.dumps(rows,indent=2))
  print(n,Counter((r['undo'],r['frame'],r['queued'],r['enqueue'],r['retire']) for r in rows))
  for r in rows[:16]:print(r['bits'],r['chars'],r['ids'],r['undo'],r['enqueue'])





