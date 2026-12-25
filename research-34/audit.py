"""Audit trial metadata and raw output checksums. No hosted calls."""
from pathlib import Path
import json,hashlib,statistics
import pilot
base=Path(__file__).resolve().parent
out=base/'pilot'
def read(p):return json.loads(p.read_text(encoding='utf8'))
summary=[]
for app,q in pilot.briefs.items():
 dmodel='sol' if app in ('soundcheck','errata') else 'astra'
 df=out/(app+'-'+dmodel+'-draft.html')
 if app not in ['errata','escapement']:continue
 assert pilot.sha(df.read_bytes())==read(df.with_suffix('.json'))['output']
 ids,body=pilot.route.select(q)
 raw=pilot.route.deferred(q)
 flags=raw.split(' checks ')[-1].split(chr(96))[0].split() if raw else []
 for model in ['astra' if dmodel=='sol' else 'sol']:
  n=app+'-'+model
  for arm in ['skill']:
   f=out/(n+'-'+arm+'.html')
   if not f.exists():
    summary.append(dict(id=f.stem,missing=True))
    continue
   meta=read(f.with_suffix('.json'))
   assert meta['output']==pilot.sha(f.read_bytes())
   assert meta['draft']==pilot.sha(df.read_bytes())
   prompt=pilot.base+pilot.style+q+'\nRevise the draft below to improve its behavior within the existing design. Return the complete file.\n'+df.read_text(encoding='utf8')
   if arm=='skill' and body:prompt+='\nInteraction pass\n'+body
   assert pilot.sha(prompt.encode())==meta['hash']
   assert meta['topics']==(flags if arm=='skill' else [])
   summary.append(dict(id=f.stem,checks=len(body) if arm=='skill' else 0,complete_script='</script>' in f.read_text(encoding='utf8').lower(),topics=meta['topics']))
print('Verified',sum('checks' in r for r in summary),'missing',[r['id'] for r in summary if r.get('missing')])
(base/'audit.json').write_text(json.dumps(summary,indent=2))


