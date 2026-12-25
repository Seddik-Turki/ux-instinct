from pathlib import Path
old=Path('../research-385')
s=(old/'interrupt.py').read_text()
s=s[:s.index('modes=')]+"""modes=['held','empty']
stages=['writing','focused','action','undo','redo','texts']
"""+s[s.index('draft='):s.index(" if mode=='away'")]+s[s.index(" def image(k)"):s.index(" p.evaluate('scrollTo")]+"""
 t=p.locator({'show1-sol-nudge':'button.reading','show2-sol-nudge':'button.angle','show2-astra-nudge':'.angle-control[role=slider]'}.get(n,'input[type=range]')).first
 assert t.is_visible()
 t.evaluate("e=>e.scrollIntoView({block:'center'})")
 if t.evaluate("e=>e.tagName")=='BUTTON':t.click()
 else:t.focus()
 p.evaluate("()=>{window.rec=[];for(const k of ['keydown','keyup','input'])window.addEventListener(k,e=>rec.push([e.type,e.isTrusted,e.target.id||e.target.tagName,e.key||'',e.repeat]),true)}")
"""+s[s.index(' def snap(k)'):s.index(' def move(g')]+"""
 snap('focused')
 if mode=='held':
  for j in range(5):
   p.keyboard.down('ArrowRight');p.wait_for_timeout(85)
  p.keyboard.up('ArrowRight')
 snap('action')
 p.keyboard.press('Control+z')
 snap('undo')
 p.keyboard.press('Control+Shift+z')
 snap('redo')
 r['events']=p.evaluate('rec')
 loc(p,n,'chat').evaluate("e=>e.scrollIntoView({block:'center'})")
 snap('texts')
"""+s[s.index('def run(a):'):]
Path('keys.py').write_text(s)
for f in ['live_tab.py','allFull.py','steps.py','ballot_test.py']:
 Path(f).write_text((old/f).read_text().replace('385','386').replace('from interrupt','from keys').replace('Press Tab','Before moving').replace('tab.writing','empty.writing').replace('away.reopen','held.texts'))

