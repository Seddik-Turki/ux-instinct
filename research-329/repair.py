from pathlib import Path
import sys
lab=Path.cwd()
base=lab.parent/'research-325'
sys.path.insert(0,str(base))
from workflow import *
name='show1-sol-nudge'
original=out/(name+'.html')
fixed=lab/'fixed.html'
if __name__=='__main__':
 raw=get(original)
 def change(a,b):
  global raw
  assert raw.count(a)==1 or ('announce()' in a and raw.count(a)==2),a
  raw=raw.replace(a,b,1)
 change('const sent = item => item.text && read(messageKey("sent", field.project, revisionId(item.version)));','const sent = item => item.text && (read(messageKey("queue", field.project, revisionId(item.version))) || read(messageKey("sent", field.project, revisionId(item.version))));')
 change('const incoming = records(`${namespace}sent:${project.id}:`)','''const sentRecords = records(`${namespace}sent:${project.id}:`);
  const queued = records(`${namespace}queue:${project.id}:`).filter(m=>!read(messageKey("sent",project,m.revision))).map(m=>({...m,queued:true}));
  const incoming = sentRecords.concat(queued)''')
 change('incoming.map(message => message.revision).join("|")','incoming.map(message => message.revision+(message.queued?"-queued":"-sent")).join("|")')
 change('    if ([...transcript.children].some(node => node.dataset.revision === message.revision)) continue;','''    const existing=[...transcript.children].find(node => node.dataset.revision === message.revision);''')
 change('    messages.push(["You", time, message.text, message.revision]);','''    const label=message.queued?time+" · Queued":time;
    if(existing){existing.querySelector(".message-meta span").textContent=label;continue}
    messages.push(["You", label, message.text, message.revision]);''')
 change('    if (!offline) announce();\n    reconcile();','''    field.input.focus({preventScroll:true});
    if (!offline) announce();
    reconcile();''')
 fixed.write_text(raw,encoding='utf8')
 fixed.with_suffix('.json').write_text(json.dumps(dict(source=matches(original)['output'],output=sha(fixed.read_bytes()))))
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in [original,fixed]:
   for w in [390,1280]:
    with application(b,f,w) as (tab,errors):
     r=dict(source=sha(f.read_bytes()),errors=errors)
     run(tab,name,r,False)
     Path(f.stem+'.'+str(w)+'.json').write_text(json.dumps(r))
     print(f.stem,w,r['ok'],r['accepted'],r['retained'],errors,flush=True)
  b.close()
