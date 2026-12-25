from check import *
dest=root/'narrow';dest.mkdir(exist_ok=True)
sample='Can we check this production reference before opening? SB-'+('1835X20'*13)
def audit(b,n,width):
 f=out/(n+'.html')
 path=dest/f'{n}.{width}.json'
 if path.exists():return
 row=dict(source=matches(f)['output'],width=width)
 with application(b,f,width) as (tab,errors):
  row['errors']=errors
  p=tab();p.wait_for_timeout(1450);p.set_default_timeout(7200)
  def snap(stage):
   image=p.screenshot(path=path.with_suffix('.'+stage+'.jpg'),quality=82)
   row[stage]=dict(image=sha(image),over=p.evaluate('document.documentElement.scrollWidth-innerWidth'),legibility=[frame.evaluate(get(root/'visible.js')) for frame in p.frames],logOver=locate(p,n,'log').evaluate('e=>e.scrollWidth-e.clientWidth'),sent=locate(p,n,'log').inner_text().count(sample))
  try:
   insert(p,n,'chat',sample)
   btn=locate(p,n,'send');btn.scroll_into_view_if_needed();p.wait_for_timeout(470)
   snap('draft')
   btn.click();p.wait_for_timeout(990);snap('result')
  except Exception as e:row['issue']=str(e)[:240]
 path.write_text(json.dumps(row))
 print(n,width,row.get('issue') or [(row[s]['over'],row[s]['logOver'],sum(v['total'] for v in row[s]['legibility']),row[s]['sent']) for s in ['draft','result']],flush=True)
with browser() as b:
 for n in sys.argv[1:] or cfg:
  for width in [390,680]:audit(b,n,width)

