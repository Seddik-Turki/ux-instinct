from common import *
from PIL import Image
from io import BytesIO
folder=root/'survey';diag=folder/'capture-artifacts'
diag.mkdir(exist_ok=True)
n=sys.argv[1]
f=out/(n+'.html')
jsonpath=folder/(n+'.json')
r=read(jsonpath)
w=1280
jpg=folder/(n+'.1280.jpg')
def band(data):
 img=Image.open(BytesIO(data)).convert('L')
 assert img.size==(1280,860)
 return sum(x<3 for x in img.resize((1,860),Image.Resampling.BOX).getdata())
assert sha(jpg.read_bytes())==r[str(w)]['image'] and band(jpg.read_bytes())>200
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 with application(b,f,w) as (tab,errors):
  p=tab();p.wait_for_timeout(1100)
  data=p.screenshot(type='jpeg',quality=83,timeout=18000)
  assert band(data)==0 and not errors
  assert [frame.evaluate(get(root/'legibility.js')) for frame in p.frames]==r[str(w)]['legibility']
  assert p.evaluate('document.documentElement.scrollWidth-innerWidth')==r[str(w)]['overflow']
  shutil.copy(jpg,diag/jpg.name);shutil.copy(jsonpath,diag/jsonpath.name)
  jpg.write_bytes(data)
  r[str(w)]['image']=sha(data);r[str(w)]['recapture']='Original capture had a full-width black band. Same source, layout, viewport and wait.'
  jsonpath.write_text(json.dumps(r))
 b.close()
