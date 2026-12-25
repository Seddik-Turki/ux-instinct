from common import *
def preview(f):
 raw=get(f)
 if f.stem=='show2-astra-nudge':
  assert matches(f)['output']=='ecea394f16a698bda238993d375d2b5612fb87877ddb3b2f64a6c7947572afe3'
  from relay import adapt
  raw=adapt(raw)
 s=render(raw)
 if 'srcdoc' not in raw:return s
 anchor='setItem(k,v){m.set(String(k),String(v))}'
 assert anchor in s
 s=s.replace(anchor,"setItem(k,v){m.set(String(k),String(v));window.dispatchEvent(new CustomEvent('preview-parent-write',{detail:[String(k),String(v)]}))}",1)
 return s.replace('</script>',get(root/'child-storage.js')+'</script>',1)
