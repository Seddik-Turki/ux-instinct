from common import *
from bridge import adapt
def preview(f):
 return render(adapt(get(f))).replace('</script>',get(root/'child-storage.js')+'</script>',1)

