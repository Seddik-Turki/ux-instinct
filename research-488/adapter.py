"""Transport shim for one nested editor in the opaque-origin comparison."""
def adapt(f,s):
 if f.stem!='show2-astra-nudge':return s
 def replace(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 replace("const call=(action,data={})=>parent.leafpressEditor(window,token,action,data);","""let sequence=0,queue=Promise.resolve(),editNo=0;
 const replies=new Map();
 function call(action,data={}){
  const id=++sequence;
  return new Promise(resolve=>{
   replies.set(id,resolve);
   parent.postMessage({lpRequest:token,id,action,data},'*');
  });
 }
 window.addEventListener('message',e=>{
  const m=e.data;
  if(e.source!==parent||m?.lpReply!==token||!replies.has(m.id))return;
  const fn=replies.get(m.id);replies.delete(m.id);fn(m.result);
 });
 function run(fn){queue=queue.then(fn)}
 function settle(s,version,caret=false){
  if(version===editNo)adopt(s,caret);
  else if(s){last=s.v;rev=s.r}
 }""")
 replace("function refresh(){adopt(call('get'))}", """function refresh(){
  const version=editNo;
  run(async()=>{if(version===editNo)settle(await call('get'),version)});
 }""")
 replace("""const s=call('edit',{v:area.value,r:rev,kind,before:prior,after:area.selectionStart});
  adopt(s);""","""const version=++editNo,input={v:area.value,kind,before:prior,after:area.selectionStart};
  run(async()=>settle(await call('edit',{...input,r:rev}),version));""")
 replace("command=true;adopt(call('history',{redo,r:rev}),true);","""command=true;
  const version=editNo;
  run(async()=>settle(await call('history',{redo,r:rev}),version,true));""")
 replace("""if(!e.repeat&&area.value.trim()&&area.value===last){
    const intent=call('intent',{r:rev,v:last});
    if(intent)call('send',{intent,r:rev,v:last});
   }""","""if(!e.repeat&&area.value.trim()){
    const v=area.value;
    run(async()=>{
     if(v!==last)return;
     const intent=await call('intent',{r:rev,v});
     if(intent)await call('send',{intent,r:rev,v});
    });
   }""")
 replace("""adopt(call('ready'));
 if(call('autofocus'))area.focus({preventScroll:true});""","""run(async()=>{
  settle(await call('ready'),0);
  if(await call('autofocus'))area.focus({preventScroll:true});
 });""")
 replace("window.leafpressEditor=(source,token,action,data={})=>{","""window.addEventListener('message',e=>{
 const m=e.data;
 if(!m?.lpRequest||!Object.values(frames).some(a=>a.token===m.lpRequest&&a.node.contentWindow===e.source))return;
 if(!['ready','autofocus','get','boundary','edit','history','intent','send'].includes(m.action))return;
 const result=window.leafpressEditor(e.source,m.lpRequest,m.action,m.data);
 e.source.postMessage({lpReply:m.lpRequest,id:m.id,result},'*');
});
window.leafpressEditor=(source,token,action,data={})=>{""")
 return s

