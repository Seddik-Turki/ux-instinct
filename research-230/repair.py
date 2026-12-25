from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-226'))
from transfer import *
exec(get(root/'handoff.py').split('with sync_playwright()')[0])
extras=get(root/'intentional.py').split('with sync_playwright()')[0].replace('def run(tab,name,r):','def repeat_test(tab,name,r):')
exec(extras)
def patch(name):
 src=out/(name+'.html')
 code=get(src)
 if 'astra' in name:
  rules=[('save();renderChat();\n  if(!state.offline)queueReply','save();renderChat();$("chatInput").focus({preventScroll:true});\n  if(!state.offline)queueReply')]
 else:
  rules=[('const chatDrafts = {};','''const chatDrafts = Object.create(null);
function restoreChat(id){
 if(Object.hasOwn(chatDrafts,id))return chatDrafts[id];
 try{return localStorage.getItem("foley:draft:"+id)||""}catch{return ""}
}
function rememberChat(id,text){
 chatDrafts[id]=text;
 try{if(text)localStorage.setItem("foley:draft:"+id,text);else localStorage.removeItem("foley:draft:"+id)}catch{}
}'''),('chatDrafts[state.project] || ""','restoreChat(state.project)'),('chatDrafts[state.project] = event.target.value;','rememberChat(state.project,event.target.value);'),('chatDrafts[state.project] = "";','rememberChat(state.project,"");')]
 for a,b in rules:
  assert code.count(a)==1,a
  code=code.replace(a,b)
 dst=lab/(name+'.html')
 dst.write_bytes(code.encode())
 dst.with_suffix('.json').write_text(json.dumps(dict(source=matches(src)['output'],output=sha(dst.read_bytes()))))
 return src,dst
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in ['show1-astra-control','show1-sol-control']:
  variants=patch(name)
  for i in range(2):
   for fixed in (i,1-i):
    f=variants[fixed]
    for label,fn in [('immediate',run_trial),('repeat',repeat_test)]:
     dest=lab/f'{name}-{i}-{fixed}-{label}.json'
     if dest.exists():continue
     with application(b,f,1280) as (tab,errors):
      r=dict(source=sha(f.read_bytes()),errors=errors)
      try:fn(tab,name,r)
      except Exception as e:r['issue']=repr(e)[:160]
      dest.write_text(json.dumps(r))
      print(dest.name,r.get('pass'),r.get('issue'),flush=True)
 b.close()
