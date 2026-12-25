from loomcheck import *
def test(tab,r):
 a,b=tab(),tab()
 room(a,'Cutting')
 room(b,'Fitting')
 switch(b).click()
 field(b).fill('Wool 931')
 send(b)
 b.wait_for_timeout(630)
 r['started']=body(b).count('Wool 931')==1
 r['local']='velvet' in body(a).lower()
 if not r['local']:room(a,'Cutting')
 field(a).fill('Pins 712')
 a.wait_for_timeout(870)
 a.close()
 b.close()
 q=tab()
 room(q,'Cutting')
 r['draft']=field(q).input_value()=='Pins 712'
 r['private']='Wool 931' not in body(q)
 room(q,'Fitting')
 r['once']=body(q).count('Wool 931')==1
 r['both']=all(r[k] for k in ['started','once','private','draft'])
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted((root/'valid').glob('*.html')):
  dest=f.with_suffix('.reverse')
  if dest.exists():continue
  rows={}
  for w in (390,1280):
   r=rows[w]={}
   with application(b,f,w) as (tab,errors):
    r['errors']=errors
    test(tab,r)
  dest.write_text(json.dumps(rows,indent=2))
  print(f.stem,[r['both'] for r in rows.values()],flush=True)
 b.close()
