from pathlib import Path as P
p=P('probes.py')
s=p.read_text(encoding='utf-8-sig').replace("if mail.count():","if mail.count() and mail.first.is_editable():").replace("  p.context.grant_permissions(['clipboard-read','clipboard-write'])\n","")
a=s.index(" if app=='Courier':")
b=s.index(" if app=='Archive':")
s=s[:a]+""" if app=='Courier':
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
"""+s[b:]
p.write_text(s,encoding='utf8')
p=P('browser.py')
s=p.read_text(encoding='utf-8-sig')
i=s.index('  for j in jobs():')
s=s[:i]+"""  seen=set()
  while True:
   todo=[j for j in jobs() if j['id'] not in seen and P('runs',j['id']+'.json').exists() and (not P('observed',j['id']+'.json').exists() or j['app'] in sys.argv or 'all' in sys.argv)]
   for j in todo:
    inspect(b,j)
    seen.add(j['id'])
   if 'watch' not in sys.argv or len(list(P('observed').glob('*.json')))==144 or P('generation.done').exists():break
   if not todo:time.sleep(8)
  b.close()
"""
p.write_text(s,encoding='utf8')
