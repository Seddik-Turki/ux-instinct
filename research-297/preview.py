from common import *
def preview(f):
 raw=get(f)
 if f.stem=='show2-astra-nudge':
  assert matches(f)['output']=='5d465c3b8141f950d0769c1bf153b10f0ca1dde6e01f069ac03d25ca3df68e60'
  from folio_preview import adapt
  raw=adapt(raw)
 s=render(raw)
 if 'srcdoc' not in raw:return s
 anchor='setItem(k,v){m.set(String(k),String(v))}'
 assert anchor in s
 s=s.replace(anchor,"setItem(k,v){m.set(String(k),String(v));window.dispatchEvent(new CustomEvent('preview-parent-write',{detail:[String(k),String(v)]}))}",1)
 return s.replace('</script>',get(root/'child-storage.js')+'</script>',1)
