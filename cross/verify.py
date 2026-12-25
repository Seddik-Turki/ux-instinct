from base import *
with sync_playwright() as pw:
 b=launch(pw)
 p=b.new_page()
 errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(Path('Compare.html').resolve().as_uri())
 print(p.locator('#summary').inner_text())
 for m in ['astra','sol']:
  p.select_option('#model',m)
  for h in ['harden','frontend']:
   p.select_option('#host',h)
   for t in p.locator('#apps button').all_text_contents():
    p.get_by_text(t,exact=True).first.click()
    p.wait_for_function("Array.from(document.querySelectorAll('figure img')).every(i=>i.naturalWidth>0)")
    assert p.locator('#matrix tr').count()==10
 p.locator('figure button').last.click()
 assert p.locator('dialog').is_visible()
 p.keyboard.press('Escape');assert not errors,errors
 p.close()
 p=page(b,'editor','');p.on('pageerror',lambda e:errors.append(str(e)))
 load(p,'editor')
 p.evaluate("document.querySelector('button.save').click();document.querySelector('.overlay').click()")
 p.wait_for_timeout(250);print('Original backdrop',errors)
 assert any('descriptionModal' in x for x in errors)
 b.close()
