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
def decide(tab,r,prefix=''):
 p=tab()
 x=text(p)
 if prefix:
  x.focus()
  x.press('Control+Home')
  p.keyboard.insert_text(prefix)
  p.wait_for_timeout(300)
 before=r['before']=state(p)
 original=before['text']
 assert original.count('Warm the pot.')==2
 expected='Simmer gently.'.join(original.rsplit('Warm the pot.',1))
 select(p,'Accept')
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
def accept(tab,r,w):decide(tab,r)
def afterTyping(tab,r,w):decide(tab,r,'Herbs first. ')
def chapters(tab,r,w):
 p=tab()
 x=text(p)
 x.fill('Walnut stock 612')
 select(p,'Bread')
 r['isolated']='Walnut stock 612' not in x.input_value()
 x.fill('River flour 285')
 p.wait_for_timeout(1750)
 p.close()
 if r.get('capture'):
  r['pairs']=[[v['name'],v['value']] for d in a.context.storage_state()['origins'] if d['origin']=='https://trial.invalid' for v in d['localStorage']]
 q=tab()
 select(q,'Soup')
 r['soup']=text(q).input_value()
 select(q,'Bread')
 r['bread']=text(q).input_value()
 r['both']=r['soup']=='Walnut stock 612' and r['bread']=='River flour 285' and r['isolated']
def concurrent(tab,r,w):
 a,b=tab(),tab()
 x,y=text(a),text(b)
 original=x.input_value()
 assert original==y.input_value()
 for field in (x,y):
  field.focus()
  field.press('Control+Home')
  field.press('Control+Shift+ArrowRight')
 for field,word in [(x,'Stew 229 '),(y,'Roast 553 ')]:
  if field.input_value()!=original:
   r['refreshed']=True
   return
  if not field.evaluate("e=>e.selectionStart===0&&e.selectionEnd>0"):raise ValueError('No selected word')
  field.press('Delete')
  field.page.keyboard.insert_text(word)
  assert word in field.input_value()
 a.wait_for_timeout(2000)
 a.close()
 b.close()
 if r.get('capture'):
  r['pairs']=[[v['name'],v['value']] for d in a.context.storage_state()['origins'] if d['origin']=='https://trial.invalid' for v in d['localStorage']]
 q=tab()
 select(q,'Soup')
 markers=['Stew 229','Roast 553']
 seen=set()
 def capture():
  visible=q.locator('body').inner_text()+'\n'+'\n'.join(q.locator('textarea:visible').evaluate_all('els=>els.map(e=>e.value)'))
  seen.update(m for m in markers if m in visible)
 r['current']=text(q).input_value()[:60]
 capture()
 select(q,'History')
 capture()
 r['controls']=q.locator('button:visible,summary:visible').all_inner_texts()[:14]
 for field in q.locator('select:visible').all():
  for i in range(min(12,field.locator('option').count())):
   if not field.locator('option').nth(i).is_disabled():
    field.select_option(index=i,timeout=900)
    q.wait_for_timeout(80)
    capture()
 for v in q.locator('summary:visible').all()[:10]:
  if not v.evaluate('e=>e.parentElement.open'):v.click()
  capture()
 for v in q.locator('button:visible').all()[:22]:
  if len(seen)==2:break
  label=v.inner_text()
  if re.search(r'\b(?:preview|inspect|view|show|read|draft [0-9]+)\b',label,re.I) and not re.search('apply|delete|replace|restore|accept|discard',label,re.I):
   v.click(timeout=1100)
   q.wait_for_timeout(120)
   capture()
 r['visible']=sorted(seen)
 r['both']=len(seen)==2
 q.close()
 t=tab()
 select(t,'Soup')
 r['unchanged']=r['current']==text(t).input_value()[:60]
def run():
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('proof-*.html')):
   if not f.with_suffix('.json').exists() or f.with_suffix('.results').exists():continue
   data=suite(b,f,[accept,afterTyping,chapters,concurrent])
   f.with_suffix('.results').write_text(json.dumps(data,indent=2))
  b.close()
if __name__=='__main__':run()
