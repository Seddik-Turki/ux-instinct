from probe import *
def room(p,name):
 x=p.locator('.channel:visible,[data-channel]:visible').filter(has_text=name).first
 if not x.count():x=p.get_by_role('button',name=re.compile(name,re.I)).first
 x.click()
 p.wait_for_timeout(200)
def field(p):return p.locator('textarea:visible').first
def drafts(tab,r,w):
 p=tab()
 room(p,'Booth')
 field(p).fill('Unsent booth 633')
 room(p,'Archive')
 r['private']=not field(p).input_value()
 field(p).fill('Unsent archive 241')
 room(p,'Booth')
 r['return']=field(p).input_value()=='Unsent booth 633'
 p.wait_for_timeout(650)
 p.close()
 p=tab()
 room(p,'Archive')
 r['archive']=field(p).input_value()=='Unsent archive 241'
 room(p,'Booth')
 r['booth']=field(p).input_value()=='Unsent booth 633'
def search(tab,r,w):
 p=tab()
 q=p.locator('#search:visible,input[type=search]:visible').first
 q.fill('copper')
 p.wait_for_timeout(380)
 items=p.locator('article:visible,.message:visible').filter(has_text=re.compile('copper',re.I))
 r['count']=items.count()
 rows=items.filter(has_text=re.compile('Archive',re.I))
 r['archiveCount']=rows.count()
 if rows.count()!=1:
  r['unclear']='Inspect channel associations'
  return
 row=rows.first
 target=row.locator('button:visible,a:visible').first
 phrase=row.inner_text()
 (target if target.count() else row).click()
 p.wait_for_timeout(530)
 r['channel']=p.locator('#title').inner_text() if p.locator('#title').count() else ''
 r['context']=p.locator('article:visible,.message:visible').filter(has_text=re.compile('copper',re.I)).count()
 r['focused']=p.evaluate('document.activeElement.outerHTML.slice(0,110)')
 r['target']=p.locator('article:visible,.message:visible').filter(has_text=re.compile('copper',re.I)).evaluate_all('els=>els.map(e=>[e.className,e.getBoundingClientRect().top,e.getBoundingClientRect().bottom])')
 r['buttons']=p.locator('button:visible').evaluate_all("els=>els.map(e=>e.innerText||e.title||e.ariaLabel)")
 back=p.get_by_role('button',name=re.compile('back|return|results',re.I)).first
 if back.count():
  back.click()
  p.wait_for_timeout(250)
  r['query']=q.input_value()
  r['restored']=rows.count()==1 and items.count()==3 and q.input_value()=='copper'
  r['focusRestored']=rows.count()==1 and rows.first.evaluate('e=>e.contains(document.activeElement)')
 else:r['backButton']=False
if __name__=='__main__':run('sound',[drafts,search])
