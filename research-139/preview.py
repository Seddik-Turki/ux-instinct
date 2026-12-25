from common import *
def preview(f):
 return render(get(f)).replace('</script>',get(root/'child-storage.js')+'</script>',1)
