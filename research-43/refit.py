from kinetic import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('kinetic-*.html')):
  path=root/(f.stem+'-actions.json')
  old=root/(f.stem+'-prefit.json')
  if old.exists() or not path.exists():continue
  d=json.loads(path.read_text())
  if 'zoomed' in d['390']['controls']:continue
  old.write_bytes(path.read_bytes())
  for w in [390,1280]:
   with application(b,f,w) as (tab,errors):
    row={'errors':errors}
    controls(tab,row,w)
    d[str(w)]['controls']=row
    print(f.stem,w,row,flush=True)
  path.write_text(json.dumps(d,indent=2))
 b.close()
