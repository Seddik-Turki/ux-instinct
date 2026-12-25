# Adapt one build's direct window references for gallery-only opaque origins.
def bridge(s):
 if 'parent.loomBridge' not in s:return s
 for before,after in [
 ('parent.loomBridge(window,op,...args)',"""parent.postMessage({loomChild:true,op,value:args[0]},'*');
  addEventListener('message',e=>{
    if(e.source!==parent||!e.data?.loomHost)return;
    const {method,args}=e.data;
    if(['focus','flush','set'].includes(method))window.editorAPI[method](...args)
  })"""),
 ('parent.document.activeElement===window.frameElement','document.hasFocus()'),
 ('composing=true;',"""composing=true;notify('busy',true);"""),
 ('pending=false;\n    clearTimeout(timer);',"""pending=false;notify('busy',false);
    clearTimeout(timer);"""),
 ('window.loomBridge=(source,op,value)=>{',"""addEventListener('message',e=>{
    if(!e.data?.loomChild)return;
    const f=fields.find(item=>item.frame&&item.frame.contentWindow===e.source);
    if(!f)return;
    if(e.data.op==='busy'){f.editBusy=!!e.data.value;return}
    window.loomBridge(e.source,e.data.op,e.data.value)
  });
  window.loomBridge=(source,op,value)=>{"""),
 ('const api=event.source.editorAPI;',"""const call=method=>(...args)=>event.source.postMessage({loomHost:true,method,args},'*');
    const api={busy:()=>!!f.editBusy,set:call('set'),flush:call('flush'),focus:call('focus')};""")]:
  assert s.count(before)==1,(before,s.count(before))
  s=s.replace(before,after)
 return s
