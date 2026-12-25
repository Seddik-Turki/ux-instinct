from common import *
def preview(f):
 code=get(f)
 # An opaque sandbox denies parent.localStorage even for an inline child.
 # Point this one store at the existing per-panel child mirror in the preview only.
 if f.stem=='show1-sol-nudge':
  assert code.count('const data = makeStore(parent);')==1
  code=code.replace('const data = makeStore(parent);','const data = makeStore(window);')
 return render(code).replace('</script>',get(root/'child-storage.js')+'</script>',1)
