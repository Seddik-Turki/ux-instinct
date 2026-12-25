from sound import *
def pair(tab,r):
 p=tab()
 room(p,'Archive')
 field(p).fill('Private 591')
 room(p,'Booth')
 field(p).fill('Private 162')
 q=p.locator('#search:visible,input[type=search]:visible').first
 for i,term in enumerate(('reading lamp','pendant')):
  q.fill('copper')
  p.wait_for_timeout(350)
  item=p.locator('article:visible,.message:visible').filter(has_text=re.compile(term,re.I))
  if item.count()!=1:raise ValueError('Identify the match manually')
  x=item.first
  if not re.search('booth',x.inner_text(),re.I):raise ValueError('Search did not identify channel')
  target=x.locator('button:visible,a:visible').first
  (target if target.count() else x).click()
  p.wait_for_timeout(540)
  record=r[term]={}
  record['channel']=p.locator('#title').inner_text() if p.locator('#title').count() else None
  record['draft']=field(p).input_value()=='Private 162'
  if item.count()!=1:raise ValueError('Target ambiguous after jump')
  record['focus']=x.evaluate('e=>e.contains(document.activeElement)')
  record['class']=x.get_attribute('class')
  record['inView']=x.evaluate("""e=>{const b=e.getBoundingClientRect(),v=document.elementFromPoint(b.left+b.width/2,b.top+b.height/2);return !!v&&e.contains(v)}""")
  back=p.get_by_role('button',name=re.compile('back|return|results',re.I)).first
  if back.count():
   back.click()
   p.wait_for_timeout(260)
   record['return']=q.input_value()=='copper' and item.count()==1
   record['returnFocus']=record['return'] and x.evaluate('e=>e.contains(document.activeElement)')
  else:record['return']=False
 room(p,'Archive')
 r['otherPrivate']=field(p).input_value()=='Private 591'
if __name__=='__main__':
 from extra import run_suite
 run_suite('sound',pair)
