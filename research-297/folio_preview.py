def adapt(raw):
 # Copy the generated model into the opaque preview editor. child-storage.js mirrors writes.
 storage=raw[raw.index('const uid=()=>Array.from'):raw.index('/* Each project owns')]
 start=raw.index('window.folio=(source,op')
 call=raw[start:raw.index("addEventListener('message',e=>{",start)]
 call=call.replace('window.folio=(source,op,...args)=>{','const call=(op,...args)=>{').replace('  const f=frames.get(source);','  const f={i,kind,p:prefix+i+"."+kind+"."};').replace('  const {i,kind,p}=f;','  const {p}=f;').replace('    update();',"    parent.postMessage('ready',origin==='null'?'*':origin);")
 model="const db=localStorage,prefix='folio.v1.';\n"+storage+call
 assert '</script' not in model
 def once(a,b):
  nonlocal raw
  assert raw.count(a)==1,a
  raw=raw.replace(a,b)
 once('function frameHTML(kind){','function frameHTML(kind,i){')
 once('frame.srcdoc=frameHTML(kind);','frame.srcdoc=frameHTML(kind,i);')
 once('<script>(${editor.toString()})();',r"""<script>const i=${i},books=${JSON.stringify(books).replaceAll('<','\\u003c')};(${editor.toString()})();""")
 once('const call=(op,...args)=>parent.folio(window,op,...args);',model+"""
  addEventListener('message',e=>{
   if(e.source!==parent||e.origin!==origin)return;
   if(e.data==='focus-preview')window.begin();
   if(e.data==='flush-preview')window.flush();
   if(e.data==='reveal-preview')window.reveal();
  });""")
 once("  e.source.postMessage('refresh',target);","  update();")
 once('if(frame.contentWindow.begin)frame.contentWindow.begin();\n          else frame.focus();',"frame.contentWindow.postMessage('focus-preview',target);")
 return raw.replace('w.flush?.()', "w.postMessage('flush-preview',target)").replace('w.reveal?.()', "w.postMessage('reveal-preview',target)")
