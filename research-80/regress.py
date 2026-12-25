from fix import *
def text(p):return p.locator('textarea:visible').first
def btn(p,word):
 x=p.get_by_role('button',name=re.compile(word,re.I))
 if not x.count():x=p.get_by_text(word,exact=True)
 return x.first
def select(p,word):
 btn(p,word).click()
 p.wait_for_timeout(280)
def state(p):
 a=btn(p,'Accept')
 return dict(text=text(p).input_value(),pending=a.count()>0 and a.is_visible() and a.is_enabled())
def decide(tab,r,action):
 prefix='At low tide. '
 p=tab()
 x=text(p)
 if prefix:
  x.focus()
  x.press('Control+Home')
  p.keyboard.insert_text(prefix)
  p.wait_for_timeout(300)
 before=r['before']=state(p)
 original=before['text']
 assert original.count('shallow')==2
 expected='rocky'.join(original.rsplit('shallow',1)) if action=='Accept' else original
 select(p,action)
 applied=r['applied']=state(p)
 r['correct']=applied['text']==expected and not applied['pending']
 x.focus()
 x.press('Control+z')
 p.wait_for_timeout(320)
 undo=r['undo']=state(p)
 r['undone']=r['correct'] and undo==before
 x.press('Control+Shift+z')
 p.wait_for_timeout(320)
 redo=r['redo']=state(p)
 if redo!=applied and undo==redo:
  x.press('Control+y')
  p.wait_for_timeout(250)
  redo=r['redoY']=state(p)
 r['redone']=r['undone'] and redo==applied
def accept(tab,r,w):decide(tab,r,'Accept')
def reject(tab,r,w):decide(tab,r,'Reject')
def history(tab,r,w):
 p=tab()
 p.on('dialog',lambda d:d.accept('Birch'))
 x=text(p)
 x.fill('Birch 419 low tide.')
 select(p,'Save version')
 p.wait_for_timeout(240)
 x.fill('Alder 632 high tide.')
 p.wait_for_timeout(850)
 p.close()
 q=tab()
 r['latest']=text(q).input_value()
 r['draft']='Alder 632' in r['latest']
 select(q,'History')
 q.locator('details summary:visible').first.click()
 q.wait_for_timeout(240)
 r['previewText']=text(q).input_value()
 r['unchanged']=r['latest']==r['previewText']
 r['view']=q.locator('body').inner_text()[:400]
 visible=lambda:'Birch 419' in q.locator('body').inner_text() or any('Birch 419' in x.input_value() for x in q.locator('textarea:visible').all())
 r['found']=visible()
 if not r['found']:
  for opt in q.locator('select:visible').all():
   for i in range(opt.locator('option').count()):
    if opt.locator('option').nth(i).is_disabled():continue
    opt.select_option(index=i)
    q.wait_for_timeout(160)
    if visible():r['found']=True;break
 if not r['found']:
  for x in q.get_by_role('button',name=re.compile(r'preview|view version|version \d|birch',re.I)).all():
   if x.is_visible():
    x.click()
    q.wait_for_timeout(170)
    if visible():r['found']=True;break
 q.close()
 z=tab()
 r['again']=text(z).input_value()
 r['preserved']=r['draft'] and r['again']==r['latest']

def reopen(tab,r,w):
 p=tab()
 x=text(p)
 x.focus()
 x.press('Control+Home')
 p.keyboard.insert_text('At low tide. ')
 p.wait_for_timeout(260)
 r['before']=state(p)
 select(p,'Accept')
 r['applied']=state(p)
 p.wait_for_timeout(900)
 p.close()
 q=tab()
 q.wait_for_timeout(230)
 r['pairs']=q.evaluate('Object.entries(localStorage)')
 r['returned']=state(q)
 r['restored']=r['returned']==r['applied'] and 'rocky' in r['applied']['text'] and not r['applied']['pending']
 text(q).focus()
 q.keyboard.press('Control+z')
 q.wait_for_timeout(290)
 r['undo']=state(q)
 r['undone']=r['restored'] and r['undo']==r['before']
 q.keyboard.press('Control+Shift+z')
 q.wait_for_timeout(290)
 r['redo']=state(q)
 r['redone']=r['undone'] and r['redo']==r['applied']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in (390,1280):
  for case in (accept,reject,history,reopen):
   with application(b,f,w) as (tab,errors):
    r={}
    case(tab,r,w)
    checks={a:v for a,v in r.items() if type(v)==bool}
    print(w,case.__name__,checks,flush=True)
    assert not errors and len(checks)>=3 and all(checks.values())
 b.close()
