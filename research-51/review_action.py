"""Use a verb-specific locator to avoid counting an Undo accept button as a pending proposal."""
from folio import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('folio-*.html')):
  path=root/(f.stem+'-actions.json')
  data=json.loads(path.read_text(encoding='utf8'))
  old=root/('before-history-'+path.name)
  if not old.exists():old.write_bytes(path.read_bytes())
  for w in (390,1280):
   with application(b,f,w) as (tab,errors):
    r={'errors':errors}
    immediate(tab,r,w)
    assert not errors
    before=data[str(w)]['immediate']
    print(f.stem,w,before.get('success'),r.get('success'),flush=True)
    if before.get('success')!=r.get('success'):
     assert f.stem=='folio-sol-r2-skill',f.stem
    data[str(w)]['immediate']=r
  tmp=path.with_suffix('.tmp')
  tmp.write_text(json.dumps(data,indent=2))
  tmp.replace(path)
 b.close()
