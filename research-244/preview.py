from common import *
from bridge import adapt
def preview(f):
 from panel import nested
 raw=nested(get(f)).replace('try { storage = parent.localStorage; }','try { storage = window.localStorage; }')
 # A sandboxed srcdoc cannot always change its URL. Preserve the local room transition.
 if 'let pendingRoom = null;' in raw:
  raw=raw.replace('history.replaceState(null, "", `#${key}`);','try{history.replaceState(null, "", `#${key}`)}catch(err){if(err.name!=="SecurityError")throw err}')
 if 'parent.studio(window,action,...args)' in raw:
  # Opaque editor frames share simulated storage over the child storage bridge.
  # Reuse the original revision logic locally in each child instead of cross-origin calls.
  start=raw.index('function read(k){')
  end=raw.index('function deliver(k)')
  store=raw[start:end]
  api=raw[raw.index('function studio(source,action,id,value){'):raw.index('window.studio=studio;')]
  api=api.replace('function studio(source,action,id,value){','function studio(source,action,id,value){')
  api=api[:api.index('  const k=Object.keys')]+'  const k=editorKey;\n'+api[api.index('  try{'):]
  raw=raw.replace('parent.studio(window,action,...args)','studio(window,action,...args)')
  raw=raw.replace('<script>(${editor.toString()})',"""<script>
const editorKey=${JSON.stringify(k)},prefix=${JSON.stringify(prefix)},sessionFallback=false;
const seed=()=>${JSON.stringify(seed(k)).replaceAll('<','\\\\u003c')};
function queueRefresh(){parent.postMessage({selvage:true,type:'saved'},'*')}
function failure(){throw Error('Preview unavailable')}
"""+store+api+';(${editor.toString()})')
 if 'const doc=frame.contentDocument;' in raw:
  assert raw.count('const doc=frame.contentDocument;')==1
  raw=raw.replace('const frame=document.createElement("iframe");','const frame=document.createElement("div");').replace('f.frame.contentDocument.execCommand','document.execCommand')
  raw=raw.replace('const doc=frame.contentDocument;',"""const doc=frame.attachShadow({mode:'open'});
  doc.open=()=>{}; doc.close=()=>{};
  doc.write=s=>{doc.innerHTML='<style>'+s.split('<style>')[1].split('</style>')[0]+'</style><textarea spellcheck="true"></textarea>'};""")
 if 'const peer = parent;' in raw and 'journal(peer.localStorage, data.key)' in raw:
  raw=raw.replace('peer.localStorage','window.localStorage')
 if 'const db=parent.deskDB;' in raw:
  assert raw.count('(${editor.toString()})(...${args})')==1
  raw=raw.replace('const db=parent.deskDB;','const db=database(window.localStorage);').replace('(${editor.toString()})(...${args})','${database.toString()}\n(${editor.toString()})(...${args})')
 s=render(adapt(raw)).replace('.contentWindow.postMessage(','.contentWindow?.postMessage(')
 if 'window.addEventListener("storage",sync)' in s or 'srcdoc' in s:
  anchor='setItem(k,v){m.set(String(k),String(v))}'
  assert anchor in s
  s=s.replace(anchor,"setItem(k,v){m.set(String(k),String(v));window.dispatchEvent(new CustomEvent('preview-parent-write',{detail:[String(k),String(v)]}))}",1)
 return s.replace('</script>',get(root/'child-storage.js')+'</script>',1)

