"""Retest all city controls at a visible action target."""
from expanded import *
def replay():
 rows={}
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome')
  for task,arm,i,h,m in jobs():
   if task!='suggestions':continue
   name=arm+'-'+str(i)
   src=root/'runs'/task/(name+'.js')
   ctx=b.new_context(service_workers='block');ctx.route('**/*',lambda r:r.abort())
   try:
    p=ctx.new_page();p.set_default_timeout(2000)
    p.set_content('<!doctype html>'+samples[task][1]+'<script>function lookup(text){return new Promise(resolve=>setTimeout(()=>resolve(text==="a"?["Athens","Austin"]:["Austin"]),text==="a"?550:40))}</script>')
    p.add_script_tag(content=src.read_text(encoding='utf8'))
    p.fill('#city','au');p.wait_for_timeout(650)
    li=p.locator('#options li').first
    target=li.locator('button:visible,a:visible,[role=button]:visible')
    inner=target.count()>0
    (target.first if inner else li).click()
    rows[name]=dict(inner=inner,ok=p.input_value('#city')=='Austin' and not p.locator('#options li:visible').count())
   except Exception as e:rows[name]=dict(ok=False,error=str(e)[:110])
   finally:ctx.close()
  b.close()
 (root/'replay.json').write_text(json.dumps(rows,indent=2))
 print(rows)
if __name__=='__main__':replay()
