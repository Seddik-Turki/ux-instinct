# Gallery only. Opaque nested frames cannot call parent functions directly.
def adapt(s):
 s=s.replace('const storage = () => parent.localStorage;', 'const storage = () => window.localStorage;')
 if 'parent.recordEditor(self,kind,t.value)' not in s:return s
 def swap(old,new):
  nonlocal s
  assert s.count(old)==1,old
  s=s.replace(old,new)
 swap('const next = parent.recordEditor(self,kind,t.value);','''const next = {v:t.value,r:String(Math.max(Date.now(),Number((row.r||'').slice(0,15)) + 1)).padStart(15,'0')+'-frame-'+Math.random().toString(36).slice(2)};
    post('frame-edit',{next});''')
 swap('parent.showEditor(self,kind,row);',"post('frame-show',{row});")
 for v in ['true','false']:swap('parent.editorComposition(self,kind,'+v+');',"post('frame-ime',{busy:"+v+"});")
 swap('parent.document.activeElement === parent.document.getElementById("send")','message.atSend')
 swap('kind,data,sent,focus,failed','kind,data,sent,focus,failed,atSend:document.activeElement===document.getElementById("send")')
 swap('function save(key,value,id){','function save(key,value,id,provided){')
 swap('const row = {r:revision(),v:value};','const row = {r:provided||revision(),v:value};')
 swap('window.recordEditor = function(source,kind,value){','window.recordEditor = function(source,kind,value,provided){')
 swap('const row = save(current+"/"+kind,value);','const row = save(current+"/"+kind,value,undefined,provided);')
 swap('if(message?.type === "ready") updateFrame(kind);','''if(message?.type === "ready") updateFrame(kind);
    if(message?.kind===kind){
      if(message.type==='frame-show')window.showEditor(event.source,kind,message.row);
      if(message.type==='frame-ime')window.editorComposition(event.source,kind,message.busy);
      if(message.type==='frame-edit' && typeof message.next?.v==='string' && /^\\d{15}-frame-[a-z0-9]+$/.test(message.next.r)){
        clock=Math.max(clock,Number(message.next.r.slice(0,15)));
        window.recordEditor(event.source,kind,message.next.v,message.next.r);
      }
    }''')
 return s

