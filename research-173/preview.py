from common import *
from bridge import adapt
def preview(f):
 s=render(adapt(get(f))).replace('.contentWindow.postMessage(','.contentWindow?.postMessage(')
 if 'window.addEventListener("storage",sync)' in s or 'srcdoc' in s:
  anchor='setItem(k,v){m.set(String(k),String(v))}'
  assert anchor in s
  s=s.replace(anchor,"setItem(k,v){m.set(String(k),String(v));window.dispatchEvent(new CustomEvent('preview-parent-write',{detail:[String(k),String(v)]}))}",1)
 return s.replace('</script>',get(root/'child-storage.js')+'</script>',1)

