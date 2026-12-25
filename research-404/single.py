from pathlib import Path
p=Path('probe.py');s=p.read_text()
s=s.replace(" tab=cfg[n].get", """ if cfg[n].get('single') and k in ('intro','script'):
  target='#designTab' if k=='intro' else '#fabricationTab'
  if p.locator(target).get_attribute('aria-selected')!='true':p.locator(target).click()
  if not p.locator('#noteInput').is_visible():p.locator('#editNote').click()
 tab=cfg[n].get""")
s=s.replace("def readall(p,n):return [val(locate(p,n,k)) for k in fields]","""def readall(p,n):
 if cfg[n].get('single'):
  # Capture hidden copy from persisted data so checking the sibling does not change focus.
  key=p.locator('.prototype.active').inner_text().strip().split()[0].lower()
  data=p.evaluate('key=>JSON.parse(localStorage.getItem("knuckle.workbench.v1")||"{}")[key]',key)
  if not data:
   p.locator('#fabricationTab').click();other=p.locator('#noteText').text_content()
   p.locator('#designTab').click();data=dict(design=p.locator('#noteText').text_content(),fabrication=other)
   p._originalCopy=data
  if p.locator('#noteInput').is_visible():
   data[p.locator('.tab.active').get_attribute('data-tab')]=val(p.locator('#noteInput'))
  return [data['design'],data['fabrication'],val(locate(p,n,'chat'))]
 return [val(locate(p,n,k)) for k in fields]""").replace("  if not data:\n   p.locator", "  if not data and hasattr(p,'_originalCopy'):data=p._originalCopy.copy()\n  if not data:\n   p.locator")
s=s.replace(" t=show(p,n,k);t.click();"," if cfg[n].get('single') and k=='chat' and p.locator('#noteInput').is_visible():p.locator('#saveNote').click()\n t=show(p,n,k);t.click();")
p.write_text(s)

