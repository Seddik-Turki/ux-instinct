def one(p,n):
 if n=='show2-astra-control':
  key=p.locator('.entry.active').get_attribute('data-entry')
  d=p.evaluate("key=>JSON.parse(localStorage.getItem('folio.forms-of-return.v1')||'{}').entries?.[key]",key)
  if not d:
   p.click('#essayTab');essay=p.input_value('#editor');p.click('#labelTab');d=dict(label=p.input_value('#editor'),essay=essay)
  return [d['label'],d['essay'],p.input_value('#chatInput')]
 i=int(p.locator('#essayTab').evaluate("e=>e.classList.contains('active')"))
 key='orchard' if 'Orchard' in p.locator('.entry.current').inner_text() else 'salt'
 values=p.evaluate("""key=>{
 const s=JSON.parse(localStorage.getItem('folio.where-water-ends.v1')||'{}')[key]
 if(!s)return null
 return [s.label,s.essay].map(v=>{const t=document.createElement('template');t.innerHTML=v;return t.content.textContent})
 }""",key)
 if not values:
  if not hasattr(p,'_fallback'):p._fallback={}
  if key not in p._fallback:
   p.locator(['#essayTab','#labelTab'][i]).click()
   other=p.locator('#editor').text_content()
   p.locator(['#labelTab','#essayTab'][i]).click()
   p._fallback[key]=[other,other]
  values=p._fallback[key].copy()
 values[i]=p.locator('#editor').text_content()
 return values+[p.locator('#messageInput').input_value()]

