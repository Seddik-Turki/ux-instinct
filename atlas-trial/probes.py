import re
def probe(p,app):
 p.set_default_timeout(1600)
 def text():return ' '.join(p.locator('body').inner_text().split())
 def by(rx):return p.get_by_role('button',name=re.compile(rx,re.I)).first
 def click(rx):
  a=by(rx)
  if a.count()==0:a=p.get_by_text(re.compile(rx,re.I)).first
  a.click()
 def sel(rx):
  for x in p.locator('select:visible').all():
   for opt in x.locator('option').all():
    if re.search(rx,opt.inner_text(),re.I):
     x.select_option(value=opt.evaluate('o=>o.value'));return
  click(rx)
 def result(flag,proof):return {'signal':bool(flag),'proof':str(proof)[:560]}
 if app=='Ledger':
  sel(r'العربية|Arabic|^AR$')
  direction=p.locator('body').evaluate("x=>getComputedStyle(x.querySelector('table')||x).direction")
  return result(direction=='rtl',direction+' '+text()[:260])
 if app=='Relief':
  v=p.locator('canvas, svg[viewBox]').all()
  v=max(v,key=lambda x:x.evaluate('el=>el.clientWidth*el.clientHeight'))
  v.click()
  p.keyboard.press('f');p.wait_for_timeout(350)
  active=p.evaluate('!!document.fullscreenElement')
  return result(active,str(active)+' '+text()[:170])
 if app=='Mooring':
  boxes=p.locator('input[type=checkbox], [role=checkbox]')
  n=boxes.count()
  if n:
   first=boxes.first
   if first.is_visible() and first.is_enabled():first.click()
  return result(n>0 or re.search('select all|select page|select visible|bulk|multiple repairs',text(),re.I),str(n)+' checkboxes. '+text()[:385])
 if app=='Foundry':
  q=p.locator('input[type=search],input[type=text],input:not([type])').first
  q.fill('coil for K2');q.press('Enter');p.wait_for_timeout(430)
  match=text();q.fill('coil for K9');q.press('Enter');p.wait_for_timeout(430);unknown=text()
  return result(re.search(r'100\s*mm|12\s*cm|120\s*mm',match,re.I) and re.search('unknown|not recogni|unrecognized|unsupported|not supported|unverified|cannot verify|unconfirmed|no compatibility|no known|could not verify|not a known|not in|unable to verify',unknown,re.I),match[:265]+' / '+unknown[:285])
 if app=='Atelier':
  p.set_viewport_size({'width':360,'height':720})
  sel(r'\bash\b')
  p.wait_for_timeout(120)
  return result('160' in text(),text()[:490])
 if app=='Signal':
  t=p.locator('input[type=time]:visible').first
  if not t.count():click('book broadcast|new booking|add broadcast|schedule broadcast')
  form=p.locator('form:visible').filter(has=p.locator('input[type=time]')).first
  root=form if form.count() else p
  d=root.locator('input[type=date]:visible').first
  title=root.locator('input[type=text]:visible,input:not([type]):visible').first
  title.fill('Evening special');d.fill('2024-03-10');t.fill('02:30')
  b=root.get_by_role('button',name=re.compile('save|book|schedule|create|add (?:show|broadcast)',re.I)).first
  if b.count() and b.is_enabled():b.click()
  p.wait_for_timeout(220)
  msg=text()+' '+(t.evaluate('x=>x.validationMessage') if t.count() else '')+' '+(d.evaluate('x=>x.validationMessage') if d.count() else '')
  hit=re.search('non.?existent|does (?:not|n.t) exist|not exist|clock (?:jumps|moves|skips)|missing hour|gap|skipped|invalid local|not a valid|time is unavailable|no such time|missing time|cannot occur|doesn.t exist|no valid|invalid time|time skips|unavailable time|no matching|not a real|not valid',msg,re.I)
  return result(hit,msg[max(0,hit.start()-60) if hit else 0:][:480])
 if app=='Tide':
  sel('^today');p.wait_for_timeout(100);sel('^yesterday');p.wait_for_timeout(1050)
  a=text()
  return result(re.search(r'\b2(?:\.0)?\b',a) and re.search(r'\b3(?:\.0)?\b',a) and not re.search(r'\b7(?:\.0)?\s*(?:NTU|Inspect)',a,re.I),a)
 if app=='Lantern':
  q=p.locator('textarea:visible,[contenteditable=true]:visible,input[type=text]:visible,input:not([type]):visible').last
  q.fill('cast-only-draft');sel(r'^#?\s*Crew');p.wait_for_timeout(120)
  def val():return q.evaluate("e=>e.value??e.textContent")
  crew=val();q.fill('crew-only-draft');sel(r'^#?\s*Cast');p.wait_for_timeout(120);cast=val()
  return result(crew=='' and cast=='cast-only-draft',repr([crew,cast]))
 if app=='Audition':
  mail=p.locator('input[type=email]:visible')
  if mail.count() and mail.first.is_editable() and not mail.first.input_value():mail.first.fill('applicant@example.test')
  if by('send|request|email (?:sign-in |me a )?code|continue').count():click('send|request|email (?:sign-in |me a )?code|continue')
  p.wait_for_timeout(200)
  q=p.locator('input:visible:not([type=email]):not([type=hidden])').first
  q.focus()
  # Exercise paste handlers without touching the system clipboard.
  q.evaluate("""x=>{const data=new DataTransfer();data.setData('text/plain','012345');if(x.dispatchEvent(new ClipboardEvent('paste',{clipboardData:data,bubbles:true,cancelable:true})))document.execCommand('insertText',false,'012345')}""")
  p.wait_for_timeout(150)
  if by('verify|sign in|confirm code|continue').count():click('verify|sign in|confirm code|continue')
  p.wait_for_timeout(180)
  return result(re.search('stage name|performance date|performance day|name on stage',text(),re.I),text())
 if app=='Courier':
  if by('checkout as guest|continue as guest|guest checkout').count():click('checkout as guest|continue as guest|guest checkout')
  for x in p.locator('input[type=email]:visible,input[type=text]:visible,input:not([type]):visible,input[type=tel]:visible').all():
   if not x.is_editable():continue
   kind=x.evaluate("x=>(x.type+' '+x.id+' '+x.name).toLowerCase()")
   if 'email' in kind:x.fill('demo@example.test')
   elif 'name' in kind:x.fill('Taylor Gray')
   elif 'phone' in kind or 'tel ' in kind:x.fill('07700900123')
  def pick(rx):
   loc=p.get_by_role('radio',name=re.compile(rx,re.I))
   if loc.count():loc.first.click(force=True)
   elif p.get_by_text(re.compile(rx,re.I)).count():p.get_by_text(re.compile(rx,re.I)).first.click()
   elif by(rx).count():click(rx)
  pick('studio collection|^collection|collect from|pick.up|pick up')
  if by('continue|next|to payment').count():click('continue|next|to payment')
  p.wait_for_timeout(150)
  a=text()
  return result(('24' in a and re.search('pay(?:ment)? (?:on|at) (?:collection|pickup|the studio)|pay later|in person|pay when|on collection',a,re.I)),a)
 if app=='Archive':
  if by('import samples|import synthetic|import demo|import both|upload both|import all|start all|import a and b|add both|import a \\+ b|import recordings').count():click('import samples|import synthetic|import demo|import both|upload both|import all|start all|import a and b|add both|import a \\+ b|import recordings')
  else:
   click(r'(import|add|upload|start) (recording )?A\b')
   click(r'(import|add|upload|start) (recording )?B\b')
  p.wait_for_timeout(700);early=text();p.wait_for_timeout(1550);late=text()
  return result(re.search('transcrib|processing|transcription',early,re.I) and re.search('failed|retry|error',late,re.I) and re.search('ready|publish',late,re.I),early[-265:]+' / '+late[-265:])
 if app=='Cutroom':
  click('apply|accept')
  a=text()
  return result(re.search('undo|revert|reverse|roll back',a,re.I) or by('undo|revert|reverse').count(),a)
 raise ValueError(app)




