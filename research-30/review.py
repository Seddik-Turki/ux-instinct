from gallery import wrap,root,out,hashlib,json
import re
tasks={
 'relay':('Relay','Go offline. Queue “Red kite” in Timing and start a draft in Launch. Reconnect twice. Check each channel, including the original composer. Repeat with two identical messages.'),
 'folio':('Folio','Accept only the second suggestion. Type a word at the end of that paragraph. Press Ctrl+Z twice, then redo twice. Watch both the text and the open suggestions. Compare keyboard and button history.'),
 'axis':('Axis','Pick the blue lens in the list. Orbit the model and move the explosion slider. Select another part in the scene, hide it and reassemble the camera. Check selection and visibility.')}
def readapp(f):
 m=json.loads(f.with_suffix('.json').read_text())
 assert hashlib.sha256(f.read_bytes()).hexdigest()==m['output']
 code=f.read_text(encoding='utf8')
 assert '</script>' in code.lower(),f
 return m,wrap(code)
def build():
 records=[]
 for modelrun in [1]:
  for name,(label,task) in tasks.items():
   draft='sol' if name=='axis' else 'astra'
   model=draft if not modelrun else ('sol' if draft=='astra' else 'astra')
   stem=name+'-'+model
   paths=[f/'pilot'/(stem+'-skill.html') for f in [root.parent/'research-29',root]]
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

