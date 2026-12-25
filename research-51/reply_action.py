"""Repeat reply checks with the class-based preview locator included."""
from relay import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('relay-*.html')):
  path=root/(f.stem+'-actions.json')
  data=json.loads(path.read_text(encoding='utf8'))
  old=root/('before-quote-'+path.name)
  if not old.exists():old.write_bytes(path.read_bytes())
  for w in (390,1280):
   with application(b,f,w) as (tab,errors):
    r={'errors':errors}
    reply(tab,r,w)
    assert not errors
    before=data[str(w)]['reply']
    print(f.stem,w,before.get('success'),r.get('success'),flush=True)
    if before.get('success')!=r.get('success'):
     print('Changed',f.stem,w,flush=True)
    data[str(w)]['reply']=r
  tmp=path.with_suffix('.tmp')
  tmp.write_text(json.dumps(data,indent=2))
  tmp.replace(path)
 b.close()

