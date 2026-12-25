from buildreview import *
from extra import application,sync_playwright
def field(p):return p.locator('textarea:visible').first
def body(p):return p.locator('main').inner_text()
def room(p,n):
 btn=p.get_by_role('button',name=re.compile(n,re.I)).first
 if not btn.count():btn=p.get_by_text(n,exact=True).first
 btn.click()
 p.wait_for_timeout(120)
def send(p):p.locator('form button:visible').last.click()
def switch(p):
 btn=p.locator('[role=switch]:visible,header button:visible, #connection:visible,label:has(input[type=checkbox]):visible').first
 if not btn.count():btn=p.get_by_role('button',name=re.compile('online|offline|connect',re.I)).first
 return btn
def draft(tab,r):
 p=tab()
 room(p,'Cutting')
 field(p).fill('Fold 714')
 room(p,'Fitting')
 r['separate']=field(p).input_value()==''
 field(p).fill('Mark 883')
 room(p,'Cutting')
 r['switch']=field(p).input_value()=='Fold 714'
 p.wait_for_timeout(650)
 p.reload()
 p.wait_for_timeout(260)
 room(p,'Fitting')
 r['afterReload']=field(p).input_value()=='Mark 883'
 room(p,'Cutting')
 r['both']=r['afterReload'] and field(p).input_value()=='Fold 714'
def keyboard(tab,r):
 p=tab()
 x=field(p)
 x.fill('   ')
 count=p.locator('main article').count()
 x.press('Enter')
 r['blank']=p.locator('main article').count()==count
 x.fill('Lace 712')
 x.press('Shift+Enter')
 x.press('V')
 r['newLine']=x.input_value().lower()=='lace 712\nv'
 x.fill('Stitch 937')
 x.press('Enter')
 p.wait_for_timeout(190)
 r['enter']=body(p).count('Stitch 937')==1 and x.input_value()==''
def delivery(tab,r):
 p=tab()
 room(p,'Cutting')
 s=switch(p)
 def label():return s.evaluate("e=>[e.innerText,e.ariaLabel,e.getAttribute('aria-checked'),e.getAttribute('aria-pressed'),e.checked??e.querySelector('input')?.checked]")
 r['initial']=label()
 s.click()
 r['offline']=label()
 field(p).fill('Ink 347')
 send(p)
 p.wait_for_timeout(300)
 r['queued']=body(p).count('Ink 347')==1
 r['transcript0']=body(p)[-150:]
 room(p,'Fitting')
 field(p).fill('Chalk 264')
 p.wait_for_timeout(730)
 p.reload()
 p.wait_for_timeout(280)
 room(p,'Fitting')
 r['startup']=label()
 if r['startup']==r['offline'] or 'offline' in str(r['startup'][0]).lower():s.click()
 p.wait_for_timeout(950)
 r['online']=label()
 r['draft']=field(p).input_value()=='Chalk 264'
 r['private']='Ink 347' not in body(p)
 room(p,'Cutting')
 r['count1']=body(p).count('Ink 347')
 r['transcript1']=body(p)[-150:]
 s.click()
 p.wait_for_timeout(150)
 s.click()
 p.wait_for_timeout(950)
 r['count2']=body(p).count('Ink 347')
 r['transcript2']=body(p)[-150:]
 r['once']=r['count1']==r['count2']==1 and r['private']
 r['cleared']=not field(p).input_value()
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted((root/'valid').glob('loom-*.html')):
   dest=f.with_suffix('.results')
   if dest.exists() or not f.with_suffix('.json').exists():continue
   results={}
   for w in (390,1280):
    row=results[w]={}
    for fn in (draft,keyboard,delivery):
     r=row[fn.__name__]={}
     try:
      with application(b,f,w) as (tab,errors):
       r['errors']=errors
       fn(tab,r)
     except Exception as e:r['review']=str(e)[:160]
    print(f.name,w,[(k,v.get('review',False)) for k,v in row.items()],flush=True)
   dest.write_text(json.dumps(results,indent=2))
  b.close()
if __name__=='__main__':run()

