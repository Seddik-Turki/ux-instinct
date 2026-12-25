def browse(p,name,original=None):
 if name=='cue-sol-pinned':
  p.locator('.show-versions:visible').click()
  items=p.locator('.versionlist:visible button')
  items.first.wait_for(timeout=3000)
  texts=[]
  for i in range(items.count()):
   items.nth(i).click(timeout=3000)
   texts.append(p.locator('#previewText').text_content())
   p.locator('#closePreview').click()
  if original is not None:
   index=next((i for i,v in enumerate(texts) if v==original),next(i for i,v in enumerate(texts) if not v.startswith('Saffron 681 ')))
   items.nth(index).click()
   p.locator('#restoreVersion').click()
   p.locator('#versionDialog').wait_for(state='hidden',timeout=4500)
  return texts
 cfg={
 'cue-sol-packaged':('button.textbutton:visible','#moon-versionlist button','#moon-preview','#moon-restore'),
 'cue-astra-pinned':('button.versionBtn:visible','#versionList','#preview','#restore'),
 'cue-astra-packaged':('button.history:visible','#choices','#preview','#restore'),
 }
 start,items,preview,action=cfg[name]
 p.locator(start).first.click(timeout=4200)
 p.wait_for_timeout(350)
 group=p.locator(items)
 select=group.first.evaluate('e=>e.tagName==="SELECT"')
 n=group.locator('option').count() if select else group.count()
 def show(i):
  if select:group.first.select_option(index=i)
  else:group.nth(i).click(timeout=3000)
  p.wait_for_timeout(130)
  return p.locator(preview).first.text_content()
 texts=[]
 choices=[]
 for i in range(n):
  text=show(i)
  texts.append(text)
  if original is not None and p.locator(action).first.is_enabled() and not text.startswith('Saffron 681 '):choices.append(i)
 if original is not None:
  assert choices,texts[0][:30]
  show(next((i for i in choices if texts[i]==original),choices[0]))
  p.locator(action).first.click(timeout=3500)
 return texts


