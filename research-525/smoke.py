from prepare import *
import tempfile
with tempfile.TemporaryDirectory() as d:
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  files={a:root.parent/'research-515/outputs'/('show1-sol-'+k+'.html') for a,k in [('control','control'),('skill','nudge')]}
  result=assemble_pairs(b,{('screen','qa',1):files},Path(d))
  assert len(list(Path(d).glob('*.jpg')))==6
  r=json.JSONDecoder().raw_decode(result.split('const records=',1)[1])[0]
  assert len(r)==1 and r[0]['taskCheck']==1 and len(r[0]['samples'][0])==3
  print('Verified six opening views from a temporary archived pair. No gallery saved.')
  b.close()
