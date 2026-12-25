from pathlib import Path
import sys
lab=Path.cwd()
code=Path('probe.py').read_text(encoding='utf8')
prefix=code.split('with sync_playwright() as pw:')[0]
exec(prefix+"""
 if not r['setup']:return
 target=two if r['final']['a'] else one
 r['target']='b' if target==two else 'a'
 if not all(r['stored']):
  r['outcome']='incomplete'
  return
 parent=cfg[name][k].split('|')[0]
 def q(sel):return locator(z,parent+'|'+sel)
 pick=q('select:visible')
 if pick.count():
  option=pick.locator('option').filter(has_text=target.strip()).first
  if not option.count():
   r['outcome']='missing label'
   return
  pick.select_option(value=option.get_attribute('value'))
  z.wait_for_timeout(460)
  if q('#keep:visible').count():q('#keep:visible').click()
 elif name=='show1-sol-nudge':
  q('#choices button:has-text("'+target.strip()+'")').click()
 elif name=='show2-sol-nudge':
  q('p.version:has-text("'+target.strip()+'")').locator('xpath=following-sibling::button[1]').click()
 else:
  r['outcome']='no visible choice'
  return
 z.wait_for_timeout(540)
 r['chosen']=value(field(z,name,k))==target+initial
 if not r['chosen']:
  r['outcome']='selection mismatch'
  return
 if k=='note':save(z,name)
 else:act(z,name,'send')
 z.wait_for_timeout(860)
 z.close()
 u=start(tab,name)
 if k=='note':
  r['applied']=value(field(u,name,'note'))==target+initial
 else:
  chat=value(field(u,name,'chat'))
  text=loc(u,name,'log').inner_text()
  r['copies']=text.count(target.strip())
  r['wrong']=(one if target==two else two).strip() in text
  r['applied']=r['copies']==1 and not r['wrong']
 r['outcome']='applied' if r['applied'] else 'reopen mismatch'
""")
assert n==280
folder=lab/'selection'
folder.mkdir(exist_ok=True)
exec('with sync_playwright() as pw:'+code.split('with sync_playwright() as pw:')[1])

