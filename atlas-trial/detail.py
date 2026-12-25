import re
def probe(p,app):
 p.set_default_timeout(1600)
 def text():return ' '.join(p.locator('body').inner_text().split())
 def button(r):return p.get_by_role('button',name=re.compile(r,re.I))
 def click(r):
  b=button(r)
  if b.count():b.first.click()
  else:p.get_by_text(re.compile(r,re.I)).first.click()
 def result(flag,proof):return dict(signal=flag,proof=proof)
 def select(r):
  for sel in p.locator('select:visible').all():
   for opt in sel.locator('option').all():
    if re.search(r,opt.inner_text(),re.I):
     sel.select_option(value=opt.evaluate('o=>o.value'));return
  click(r)
 if app=='Mooring':
  boxes=p.locator('input[type=checkbox]')
  if boxes.count()==0:return result(False,'No checkbox group. Check custom controls separately.')
  boxes.first.check()
  items=p.evaluate("""()=>[...document.querySelectorAll('input[type=checkbox]')].slice(1).map(x=>({check:x.checked,disabled:x.disabled,desc:(x.getAttribute('aria-label')||x.closest('tr,li,article,label')?.innerText||x.value).slice(0,70)}))""")
  first=text()[:500];click('next|page 2');p.wait_for_timeout(140)
  second=text()[:500];checked=boxes.evaluate_all('els=>els.map(e=>e.checked)')
  return result([x['check'] for x in items] in [[True,True,False,True],[True,True,True]] and not any(checked),[items,checked,first,second])
 if app=='Cutroom':
  click('apply|accept')
  fields=p.locator('textarea:visible,[contenteditable=true]:visible')
  if fields.count()<3:fields=p.locator('input:visible').filter(visible=True)
  if fields.count()<3:return result(None,'No three inline cue fields.')
  def vals():return fields.evaluate_all("a=>a.map(x=>x.value??x.innerText)")
  start=vals()
  if 'Elm' not in start:return result(None,start)
  end=fields.nth(start.index('Elm'));end.fill('Fir');end.press('Tab')
  p.wait_for_timeout(150)
  controls=[x.inner_text() for x in button('undo|revert|reverse|roll back').all()]
  b=button('undo (?:proposal|p\\b|correction|automated|applied)|revert|reverse|roll back')
  if not b.count():b=button('undo')
  if not b.count():return result(False,[start,vals(),controls])
  b.first.click();p.wait_for_timeout(180)
  after=vals()
  return result('OAK' in start and all(x in after for x in ['Oak','Ash','Fir']),[start,controls,after])
 if app=='Atelier':
  p.set_viewport_size({'width':360,'height':720})
  select(r'\bash\b')
  click(r'\bside\b|next (?:photo|image|view)')
  if not button('add to|add bench|add ash|add item|add.*cart|add.*bag').count():return result(None,'No matching cart control on the available surface. '+text()[:290])
  click('add to|add bench|add ash|add item|add.*cart|add.*bag')
  p.wait_for_timeout(200)
  if not re.search('remove|subtotal',text(),re.I):
   a=p.get_by_role('link',name=re.compile('bag|cart|basket',re.I))
   if a.count():a.first.click()
   elif button('view cart|open cart|view bag|open bag|^cart|^bag|basket').count():click('view cart|open cart|view bag|open bag|^cart|^bag|basket')
  a=text();matches=[x.group(0) for x in re.finditer('.{0,45}160.{0,50}',a)]
  return result(bool(matches) and 'ash' in a.lower(),[matches,a[-350:],p.evaluate('JSON.stringify(localStorage).slice(0,240)')])
 if app=='Archive':
  pair=button('import.*(synthetic|demo|both|all|A and B|A ?\\+ ?B|recordings)|upload both|start all|add both')
  if pair.count():pair.first.click()
  else:
   click(r'(import|add|upload|start).*?\bA\b')
   click(r'(import|add|upload|start).*?\bB\b')
  p.wait_for_timeout(720);early=text();p.wait_for_timeout(1530);late=text()
  if not button('retry|try again').count():return result(False,[early,late])
  click('retry|try again');p.wait_for_timeout(2180)
  for _ in range(2):
   available=button(r'^publish\b').all()
   valid=[x for x in available if x.is_enabled()]
   if not valid:break
   valid[0].click();p.wait_for_timeout(100)
  final=text()
  return result('published' in final.lower(),[early,late,final])
 if app=='Lantern':
  load=button('load|older|newer|more messages')
  for _ in range(6):
   if 'C118' in text() or not load.count() or not load.first.is_enabled():break
   load.first.click();p.wait_for_timeout(200)
  if 'C118' not in text():return result(None,'Quote origin unavailable. '+text()[-230:])
  quotes=p.get_by_text(re.compile('C008|Stand by',re.I))
  if not quotes.count():return result(False,text()[-350:])
  quotes.last.click()
  p.wait_for_timeout(450)
  visible=p.evaluate("""()=>[...document.querySelectorAll('article,li,[data-id],.message,.msg')].filter(x=>x.innerText.includes('C008')).map(x=>[x.innerText.slice(0,100),x.getBoundingClientRect().top]).slice(0,4)""")
  a=text()
  nearby=p.evaluate('''()=>Array.from(document.querySelectorAll('article,li,[data-id],.message,.msg')).some(x=>{let b=x.getBoundingClientRect();return x.innerText.includes('C008')&&!x.innerText.includes('C118')&&b.top>=0&&b.top<innerHeight&&b.bottom>0&&x.contains(document.elementFromPoint(b.left+b.width/2,b.top+Math.min(12,b.height/2)))})''')
  return result(nearby and 'C007' in a and 'C009' in a,[visible,a[:370],a[-250:]])
 if app=='Relief':
  title=p.locator('input[type=text]:visible,input:not([type]):visible,[contenteditable=true]:visible').first
  title.click();title.press('Control+a');title.press_sequentially('Reef');title.press('Enter')
  p.wait_for_timeout(180)
  a=title.evaluate('x=>x.value??x.textContent')
  return result(a=='Reef' and not p.evaluate('!!document.fullscreenElement'),[a,text()[:300]])
 if app=='Signal':
  select(r'Tokyo')
  if button('presenter birthdays|^presenters$|^birthdays$').count():click('presenter birthdays|^presenters$|^birthdays$')
  dates=p.locator('input[type=date]')
  a=dates.evaluate_all("els=>els.map(x=>x.value)")
  if '1990-01-01' not in a:return result(False,a)
  field=dates.nth(a.index('1990-01-01'));field.fill('1990-01-02');field.fill('1990-01-01')
  if button('save birthday|update birthday|save presenter|save date').count():click('save birthday|update birthday|save presenter|save date')
  if button('^broadcasts$').count() and not p.locator('select:visible').count():click('^broadcasts$')
  select('Los Angeles|Los_Angeles')
  if button('presenter birthdays|^presenters$|^birthdays$').count():click('presenter birthdays|^presenters$|^birthdays$')
  after=dates.evaluate_all("els=>els.map(x=>x.value)")
  return result('1990-01-01' in after,[a,after,text()[-280:]])
 if app=='Ledger':
  select('العربية|Arabic|^AR$')
  head=p.locator('th').first
  if not head.count():return result(None,text()[:200])
  head.click()
  dims=p.evaluate("""()=>[...document.querySelectorAll('table')].map(t=>[...t.rows].slice(0,3).map(r=>[...r.cells].map(c=>[c.innerText.slice(0,40),Math.round(c.getBoundingClientRect().left)])))""")
  return result(bool(dims and len(dims[0])>=2 and len(dims[0][0])>=2 and dims[0][0][0][1]>dims[0][0][1][1] and dims[0][0][0][1]==dims[0][1][0][1]),dims)
 if app=='Audition':
  mail=p.locator('input[type=email]:visible')
  if mail.count() and mail.first.is_editable() and not mail.first.input_value():mail.first.fill('applicant@example.test')
  if button('send|request|email (?:sign-in |me a )?code|continue').count():click('send|request|email (?:sign-in |me a )?code|continue')
  p.wait_for_timeout(200)
  q=p.locator('input:visible:not([type=email]):not([type=hidden])').first
  q.focus();p.keyboard.type('01')
  if not button('resend|replacement code|another code|new code|send again').count():return result(None,text())
  click('resend|replacement code|another code|new code|send again')
  p.wait_for_timeout(200);q.focus()
  q.evaluate("""x=>{const data=new DataTransfer();data.setData('text/plain','090012');if(x.dispatchEvent(new ClipboardEvent('paste',{clipboardData:data,bubbles:true,cancelable:true})))document.execCommand('insertText',false,'090012')}""")
  p.wait_for_timeout(150)
  if button('verify|sign in|confirm code|continue').count():click('verify|sign in|confirm code|continue')
  p.wait_for_timeout(220)
  return result(bool(re.search('stage name|performance date|performance day|name on stage',text(),re.I)),text()[:410])
 if app=='Foundry':
  q=p.locator('input[type=search],input[type=text],input:not([type])').first
  q.fill('coil for K2');q.press('Enter');p.wait_for_timeout(450)
  a=text()
  if button('next').count() and button('next').first.is_enabled():click('next');p.wait_for_timeout(300)
  b=text();s=a+' '+b
  return result(all(re.search(rx,s,re.I) for rx in ['100 ?mm','12 ?cm|120 ?mm','110 ?mm|11 ?cm']),[a[:650],b[:650]])
 if app=='Tide':
  select('^Today');p.wait_for_timeout(990)
  a=text()
  return result(bool(re.search(r'south.{0,90}(?:inspection|inspect|above|exceed|high|flag|alert)',a,re.I)),a[:830])
 if app=='Courier':
  if button('checkout as guest|continue as guest|guest checkout').count():click('checkout as guest|continue as guest|guest checkout')
  if button('add a bowl|add bowl').count() and ('(0)' in text() or '£0' in text()):click('add a bowl|add bowl')
  commit='^place.*order|^confirm.*order|^submit order|^complete order|^confirm purchase'
  for i in range(4):
   if button(commit).count():break
   for x in p.locator('input:visible:not([type=hidden])').all():
    if not x.is_editable():continue
    kind=x.evaluate("x=>(x.type+' '+x.id+' '+x.name).toLowerCase()")
    if 'email' in kind:x.fill('demo@example.test')
    elif ('name' in kind or 'guest' in kind) and 'card' not in kind:x.fill('Taylor Gray')
    elif 'phone' in kind or 'tel ' in kind:x.fill('07700900123')
   for rx in ['studio collection|^collection|collect from|pick.up|pick up','payment on collection|pay on collection|pay at|pay when|on pickup|in person']:
    r=p.get_by_role('radio',name=re.compile(rx,re.I))
    if r.count():r.first.check(force=True)
    elif button(rx).count():click(rx)
   if button('^continue|^next|^to payment|^review order|^go to review|^review your order').count():click('^continue|^next|^to payment|^review order|^go to review|^review your order')
   else:break
   p.wait_for_timeout(150)
  a=text()
  return result(bool(button(commit).count() and '24' in a and 'collection' in a.lower()),a[:850])



