from pathlib import Path
p=Path('probe.py');s=p.read_text()
s=s.replace('def val(t):',"""def show(p,n,k):
 tab=cfg[n].get('tabs',{}).get(k)
 if tab:
  target=cfg[n][k]
  node=p.locator(target[0] if type(target)==list else target).first
  if not node.is_visible():
   p.locator(tab).first.click();p.wait_for_timeout(220)
 return locate(p,n,k)
def val(t):""")
s=s.replace("t=locate(p,n,k);t.click()","t=show(p,n,k);t.click()").replace("t=locate(p,n,'intro')","t=show(p,n,'intro')").replace("else:locate(p,n,k).click()","else:show(p,n,k).click()").replace("   p.wait_for_timeout(230)","   if mode=='peer' or k in ('reopen','sent','final','other','return'):show(p,n,'chat')\n   p.wait_for_timeout(230)")
p.write_text(s)
for f in ['delivery.py','live_tab.py']:
 p=Path(f);s=p.read_text().replace("   t=locate(z,n,'chat')","   t=show(z,n,'chat')").replace('   t.wait_for_timeout(180)',"   if k!='blur':show(t,n,'chat')\n   t.wait_for_timeout(180)").replace("locate(p,n,'intro').click()", "show(p,n,'intro').click()").replace("   send=locate(t,n,'send')","   send=show(t,n,'send')").replace("field=locate(p,n,'chat')","field=show(p,n,'chat')")
 p.write_text(s)
