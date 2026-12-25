def isolated(s):
 if "parent.palabraCommit(window" not in s:return s
 def swap(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 swap("const transact = (type, data) => parent.palabraCommit(window, config.token, type, data);","""let serial=0, writes=Promise.resolve();
 const waiting=new Map();
 function transact(action, payload){
   const request=++serial;
   return new Promise(resolve=>{
    waiting.set(request,resolve);
    tell('preview-op',{request,action,payload});
   });
 }
 window.addEventListener('message',event=>{
   const msg=event.data;
   if(event.source!==parent||!trusted(event.origin)||msg?.desk!==config.token||msg.type!=='preview-result')return;
   const cb=waiting.get(msg.request);
   if(cb){waiting.delete(msg.request);cb(msg.result)}
 });""")
 swap("function flush() {","""function flush(){
   if(composing)return Promise.resolve(false);
   const value=input.value;
   writes=writes.then(()=>saveCurrent(value));
   return writes;
 }
 async function saveCurrent(value) {""")
 swap("if (composing || input.value === revision.text) return !composing;","if(value===revision.text)return true;")
 swap("const result = transact('save', {base:revision.id, value:input.value});","const result=await transact('save',{base:revision.id,value});")
 swap("input.addEventListener('compositionend', event => {","input.addEventListener('compositionend', async event => {")
 swap("const latest = transact('read');","const latest = await transact('read');")
 for anchor in ["picker.addEventListener('change', ","send.addEventListener('click', "]:
  swap(anchor+'() => {',anchor+'async () => {')
 for key in ['choose','send']:
  swap("const result = transact('"+key+"'","const result = await transact('"+key+"'")
 s=s.replace('!flush()) return;', '!(await flush())) return;')
 swap("if (input.value === revision.text || flush()) adopt(transact('read') || state);","if(input.value===revision.text)adopt(state);else flush();")
 swap("panel.element.contentWindow.palabraFlush?.(panel.token);","/* input is forwarded with each committed change */")
 swap("if (event.data.type === 'ready') sync(field);","""if(event.data.type==='preview-op'){
  const {request,action,payload}=event.data.data;
  if(!Number.isSafeInteger(request)||!['read','save','send','choose'].includes(action))return;
  const result=window.palabraCommit(event.source,event.data.desk,action,payload);
  event.source.postMessage({desk:event.data.desk,type:'preview-result',request,result},localFile?'*':origin);
  return;
 }
 if (event.data.type === 'ready') sync(field);""")
 return s
