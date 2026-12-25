from gallery import wrap,root,out,hashlib,json
import re
tasks={
 'relay':('Relay','Go offline. Queue “Red kite” in Timing and start a draft in Launch. Reconnect twice. Check each channel, including the original composer. Repeat with two identical messages.'),
 'folio':('Folio','Accept the terracotta edit. Press Ctrl+Z immediately without touching the text. Check both suggestions and redo. Repeat with typing in between. Look for a way to undo without a keyboard. Restart the pair. Add “red clay, then ” at the start of the last paragraph. Wait for Saved locally, then accept the terracotta edit. Check the original phrase and the suggestion count.'),
 'axis':('Axis','Try a phone-sized window. Explode the camera and tap the red battery. Orbit, then choose the lens from the list. Try hiding it and reassembling. Check focus, selection and visibility.')}
def readapp(f):
 m=json.loads(f.with_suffix('.json').read_text())
 assert hashlib.sha256(f.read_bytes()).hexdigest()==m['output']
 code=f.read_text(encoding='utf8')
 assert '</script>' in code.lower(),f
 return m,wrap(code)
def build():
 records=[]
 for modelrun in [0]:
  for name,(label,task) in tasks.items():
   draft='sol' if name=='axis' else 'astra'
   model='sol'
   stem=name+'-'+model
   paths=[f/'pilot'/(stem+'-skill.html') for f in [root.parent/('research-30' if name=='folio' else 'research-29'),root]]
   if not all(f.exists() and f.with_suffix('.json').exists() for f in paths):continue
   (a,x),(b,y)=map(readapp,paths)
   assert a['draft']==b['draft']==hashlib.sha256((out/(name+'-'+draft+'-draft.html')).read_bytes()).hexdigest()
   assert a['model']==b['model'] and a['brief']==b['brief']
   records.append(dict(id=stem,label=label,model=a['model'],task=task,apps=[x,y]))
 assert records
 template=(root/'review.template.html').read_text(encoding='utf8')
 dest=root/'Review.html'
 tmp=dest.with_suffix('.tmp')
 tmp.write_text(template.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
 tmp.replace(dest)
 print([r['id'] for r in records])
if __name__=='__main__':build()

