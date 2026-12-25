from overlap import *
src=item('cue-astra-delta')
dst=work/'outputs/cue-astra-pinned.html'
s=get(src)
assert s.count('if(s.value.id===v.id||s.composing')==1
s=s.replace('if(s.value.id===v.id||s.composing','''// A send can move focus before the click is delivered. Keep the visible unsent revision.
 if(f==="chat"&&s.value.text.trim()&&!db.getItem(key(r,"message."+s.value.id)))return;
 if(s.value.id===v.id||s.composing''')
s=s.replace('node.querySelector(".send").onclick=()=>post(r.chat,{type:"submit"});','''const sendButton=node.querySelector(".send");
 let press=null;
 sendButton.addEventListener("pointerdown",()=>{press={frame:r.chat.frame,id:r.chat.value.id}});
 sendButton.addEventListener("pointercancel",()=>{press=null});
 sendButton.onclick=e=>{
   const expected=e.detail?press:null;press=null;
   if(expected&&(expected.frame!==r.chat.frame||expected.id!==r.chat.value.id)){
    document.querySelector("#notice").textContent="Draft changed. Review it before sending.";return;
   }
   post(r.chat,{type:"submit"});
 };''')
assert 'const expected=e.detail' in s
dst.write_text(s,encoding='utf8')
dst.with_suffix('.json').write_text(json.dumps(dict(output=sha(dst.read_bytes()),original=sha(src.read_bytes()))))
s=get(work/'timing.py').replace('  f=item(name)\n  verify(f)',"""  name='cue-astra-pinned'
  f=work/'outputs'/(name+'.html')""")
(work/'pinned_test.py').write_text(s,encoding='utf8')
