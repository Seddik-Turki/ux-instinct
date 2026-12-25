from probe import *
f=here/'manual.html'
def build():
 src=files['guided']
 s=get(src)
 def patch(a,b):
  nonlocal s
  assert s.count(a)==1
  s=s.replace(a,b)
 patch('editor.oninput=()=>{if(editor.value!==state.text)change({...state,text:editor.value})};',"""let composing=false;
function recordEdit(){
  if(editor.value!==state.text)change({...state,text:editor.value});
}
editor.addEventListener('compositionstart',()=>{composing=true});
editor.oninput=e=>{if(!composing&&!e.isComposing)recordEdit()};
editor.addEventListener('compositionend',()=>{
  composing=false;
  recordEdit();
});""")
 patch('if(panel.open ||','if(composing || e.isComposing || e.keyCode===229 || panel.open ||')
 patch('if(e.cancelable &&','if(!composing && !e.isComposing && e.cancelable &&')
 f.write_bytes(s.encode())
 f.with_suffix('.json').write_text(json.dumps(dict(manual=True,output=sha(f),source=sha(src))))
if __name__=='__main__':
 build()
 test({'manual':f})
