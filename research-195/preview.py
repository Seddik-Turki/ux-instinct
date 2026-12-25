from common import *
from bridge import adapt
def preview(f):
 from panel import nested
 from opaque import isolated
 raw=isolated(nested(get(f)))
 if 'const doc=frame.contentDocument;' in raw:
  assert raw.count('const doc=frame.contentDocument;')==1
  raw=raw.replace('const frame=document.createElement("iframe");','const frame=document.createElement("div");').replace('f.frame.contentDocument.execCommand','document.execCommand')
  raw=raw.replace('const doc=frame.contentDocument;',"""const doc=frame.attachShadow({mode:'open'});
  doc.open=()=>{}; doc.close=()=>{};
  doc.write=s=>{doc.innerHTML='<style>'+s.split('<style>')[1].split('</style>')[0]+'</style><textarea spellcheck="true"></textarea>'};""")
 s=render(adapt(raw)).replace('.contentWindow.postMessage(','.contentWindow?.postMessage(')
 if 'window.addEventListener("storage",sync)' in s or 'srcdoc' in s:
  anchor='setItem(k,v){m.set(String(k),String(v))}'
  assert anchor in s
  s=s.replace(anchor,"setItem(k,v){m.set(String(k),String(v));window.dispatchEvent(new CustomEvent('preview-parent-write',{detail:[String(k),String(v)]}))}",1)
 return s.replace('</script>',get(root/'child-storage.js')+'</script>',1)

