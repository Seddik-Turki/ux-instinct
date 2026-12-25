from harness import *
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
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in out.glob('*.html'):
   d=f.with_suffix('.history')
   if d.exists() or not f.with_suffix('.json').exists():continue
   data=suite(b,f,[history])
   d.write_text(json.dumps(data,indent=2))
  b.close()
