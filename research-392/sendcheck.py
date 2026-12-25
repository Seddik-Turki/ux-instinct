from workflow import *
n='show1-astra-nudge'
src=out/(n+'.html');meta=matches(src)
f=root/'diagnostic'/src.name
s=get(src)
assert s.count('id="send"')==2
for name in ['angle','expand','reset','chat','report','send']:
 assert s.count('id="'+name+'"')==2
 s=s.replace('<symbol id="'+name+'"','<symbol id="icon-'+name+'"').replace('href="#'+name+'"','href="#icon-'+name+'"')
f.write_text(s,encoding='utf8')
f.with_suffix('.json').write_text(json.dumps(dict(parent=meta['output'],output=sha(f.read_bytes()),experimental=True)))
result=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for app in [src,f]:
  with application(b,app,1280) as (tab,errors):
   p=tab();p.wait_for_timeout(920)
   slider=loc(p,n,'angle');slider.focus();p.keyboard.press('ArrowRight');p.wait_for_timeout(320)
   measurement=[slider.input_value(),loc(p,n,'readAngle').input_value()]
   act(p,n,'chatTab')
   if not loc(p,n,'chat').is_visible():
    result.append(dict(angle=measurement,chat=False,errors=errors))
    continue
   t=field(p,n,'chat');write(p,t,'Gilt 852')
   button=loc(p,n,'send')
   active=button.is_enabled()
   if active:button.click()
   p.wait_for_timeout(410)
   clicked=loc(p,n,'log').inner_text().count('Gilt 852')
   t.click();t.press('Control+a');p.keyboard.insert_text('Marble 352');p.keyboard.press('Enter')
   p.wait_for_timeout(450)
   sent=loc(p,n,'log').inner_text().count('Marble 352')
   result.append(dict(angle=measurement,chat=True,enabled=active,click=clicked,enter=sent,errors=errors))
 b.close()
print(result)
(root/'diagnostic'/'send.json').write_text(json.dumps(result))
