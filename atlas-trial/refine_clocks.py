from pathlib import Path as P
p=P('probes.py')
s=p.read_text(encoding='utf-8-sig')
s=s[:s.index("  d=p.locator('input[type=date]")]+"""  t=p.locator('input[type=time]:visible').first
  form=p.locator('form:visible').filter(has=p.locator('input[type=time]')).first
  root=form if form.count() else p
  d=root.locator('input[type=date]:visible').first
  title=root.locator('input[type=text]:visible,input:not([type]):visible').first
  title.fill('Evening special');d.fill('2024-03-10');t.fill('02:30')
  b=root.get_by_role('button',name=re.compile('save|book|schedule|create|add (?:show|broadcast)',re.I)).first
  if b.count() and b.is_enabled():b.click()
  p.wait_for_timeout(220)
  msg=text()+' '+t.evaluate('x=>x.validationMessage')+' '+d.evaluate('x=>x.validationMessage')
  hit=re.search('non.?existent|does (?:not|n.t) exist|not exist|clock (?:jumps|moves|skips)|missing hour|gap|skipped|invalid local|not a valid|time is unavailable|no such time|missing time|cannot occur|doesn.t exist|no valid|invalid time|time skips|unavailable time|no matching|not a real|not valid',msg,re.I)
  return result(hit,msg[max(0,hit.start()-60) if hit else 0:][:480])
"""+s[s.index(" if app=='Tide'"):]
p.write_text(s,encoding='utf8')
p=P('detail.py')
s=p.read_text(encoding='utf-8-sig')
s=s.replace("  quotes=p.get_by_text(re.compile('C008|Stand by',re.I))","""  load=button('load|older|newer|more messages')
  for _ in range(6):
   if 'C118' in text() or not load.count() or not load.first.is_enabled():break
   load.first.click();p.wait_for_timeout(200)
  if 'C118' not in text():return result(None,'Quote origin unavailable. '+text()[-230:])
  quotes=p.get_by_text(re.compile('C008|Stand by',re.I))""")
s=s.replace("  return result('C007' in a and 'C009' in a,[visible,a[:370],a[-250:]])","""  nearby=p.evaluate('''()=>Array.from(document.querySelectorAll('article,li,[data-id],.message,.msg')).some(x=>{let b=x.getBoundingClientRect();return x.innerText.includes('C008')&&!x.innerText.includes('C118')&&b.top>=0&&b.top<innerHeight&&b.bottom>0&&x.contains(document.elementFromPoint(b.left+b.width/2,b.top+Math.min(12,b.height/2)))})''')
  return result(nearby and 'C007' in a and 'C009' in a,[visible,a[:370],a[-250:]])""")
p.write_text(s,encoding='utf8')
