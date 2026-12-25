from common import *
def preview(f):
 from adapter import adapt
 raw=adapt(f,get(f))
 s=render(raw)
 if 'connectPane' in raw or 'srcdoc' not in raw:return s
 anchor='setItem(k,v){m.set(String(k),String(v))}'
 assert anchor in s
 s=s.replace(anchor,"setItem(k,v){m.set(String(k),String(v));window.dispatchEvent(new CustomEvent('preview-parent-write',{detail:[String(k),String(v)]}))}",1)
 return s.replace('</script>',get(root/'child-storage.js')+'</script>',1)
