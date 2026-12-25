from pathlib import Path
def sub(n,a,b):
 p=Path(n+'.py')
 s=p.read_text(encoding='utf8')
 assert a in s
 p.write_text(s.replace(a,b),encoding='utf8')
sub('exercise'," getloc(p,key,name).click(timeout=7000)", """ if name=='show1-sol-nudge' and key in ('start','home','other'):
  index=1 if key=='other' else 0
  for kind in ('care','chat'):
   p.locator('[data-open='+kind+']').nth(index).click(timeout=5000)
   p.wait_for_timeout(460)
  return
 if key=='edit' and not getloc(p,key,name).is_visible() and fields(p,name)[0].is_visible():return
 getloc(p,key,name).click(timeout=7000)""")
sub('ime_trace',"    if ix==0 and 'edit'","    if name=='show1-sol-nudge':interact(p,'home',name)\n    if ix==0 and 'edit'")
sub('live',"  switch('#chatTab')","""  if name=='show1-sol-nudge':
   for kind in ('care','chat'):
    frame.locator('[data-open='+kind+']').first.click()
    p.wait_for_timeout(420)
  switch('#chatTab')""")

