from gallery import wrap,root,out,hashlib,json
import re
tasks={
 'soundcheck':('Soundcheck','Go offline. Send “Early cue” in Strings and start an unsent note in Crew. Reconnect twice. Check both rooms. Try a reply and switch rooms before sending.'),
 'errata':('Errata','Accept the second blue glass replacement and immediately undo, then redo. Restart. Add a few words to the start of the translation, wait two seconds and try accepting again. Check both occurrences and the remaining proposal.'),
 'roster':('Roster','Start applications for two productions. Give each a distinct note. Save, change productions and return. Try submitting an incomplete application. Check what survives.'),
 'escapement':('Escapement','Inspect the dial markings at high zoom. Look for blur or stray internal edges. Explode the timer, choose the red hammer and orbit. Hide it. Pick another visible part and collapse the timer. Try the fullscreen action and F while the scene has focus.')}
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
   draft='sol' if name in ('soundcheck','errata') else 'astra'
   model=draft if not modelrun else ('sol' if draft=='astra' else 'astra')
   stem=name+'-'+model
   paths=[d/'pilot'/(stem+'-skill.html') for d in [root.parent/'research-36',root]]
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

