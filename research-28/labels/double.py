"""Test actual text across preview, cancellation, restoration, list switching and rehydration."""
from lab import *
import sys
mark='Control swatch 908. Keep this edit.'
def room(fr,name):
 fr.get_by_role('button',name=re.compile(name,re.I)).first.click()
def previewable(fr):return fr.locator('[data-version],button.version')
def stable(fr):return fr.locator('textarea').first
def select_snapshot(fr):
 fr.get_by_role('button',name=re.compile('^Snapshots',re.I)).first.click()
 versions=previewable(fr)
 assert versions.count()>=2,'need two versions'
 versions.last.click()
def probe(b,f,w):
 with load(b,f,w) as (p,fr,errors):
  p.screenshot(path=out/(f.stem+str(w)+'.png'))
  r=dict(errors=errors,overflow=fr.evaluate('document.documentElement.scrollWidth>innerWidth'))
  p.on('dialog',lambda d:d.accept())
  room(fr,'Repair log')
  other=stable(fr).input_value()
  title=fr.locator('input').first.input_value()
  room(fr,'Loom studies')
  live=stable(fr)
  r['distinct_work']=live.input_value()!=other and fr.locator('input').first.input_value()==title
  live.fill(mark)
  live.evaluate('e=>e.setSelectionRange(4,10)')
  p.wait_for_timeout(420)
  select_snapshot(fr)
  r['preview_preserves']=live.input_value()==mark
  undo=fr.get_by_role('button',name=re.compile('cancel|close preview|dismiss|back to (?:versions|snapshots)',re.I))
  r['cancel_available']=bool(undo.count())
  if undo.count():undo.first.click()
  else:fr.get_by_role('button',name=re.compile('Sync history',re.I)).first.click()
  r['after_exit']=live.input_value()==mark
  r['selection_after_exit']=live.evaluate("e=>[e.selectionStart,e.selectionEnd]")
  select_snapshot(fr)
  expected=fr.locator('.preview p').first
  target=expected.text_content() if expected.count() else None
  fr.get_by_role('button',name=re.compile('restore|recover as new note',re.I)).first.click()
  confirm=fr.get_by_role('button',name=re.compile('confirm|yes, restore',re.I))
  if confirm.count():confirm.first.click()
  p.wait_for_timeout(470)
  recovered=live.input_value()
  copy_mode='copy' in fr.locator('#title').input_value().lower()
  r['copy_mode']=copy_mode
  r['changed']=mark!=recovered and len(recovered)>5
  r['matches_preview']=recovered==target if target else None
  room(fr,'Repair log')
  r['other_notebook_intact']=live.input_value()==other
  room(fr,'Loom studies')
  r['default_after_return']=live.input_value()==recovered
  originals=fr.locator('#notes button')
  for j in range(originals.count()):
   originals.nth(j).click()
   if live.input_value()==mark:break
  assert live.input_value()==mark
  select_snapshot(fr)
  fr.get_by_role('button',name=re.compile('restore|recover as new note',re.I)).first.click()
  if confirm.count():confirm.first.click()
  p.wait_for_timeout(400)
  store=stored(fr)
 with load(b,f,w,store=store) as (p,fr,errors2):
  room(fr,'Loom studies')
  rows=fr.locator('#notes button')
  titles=rows.all_inner_texts()
  r['fully_visible']=rows.locator('small').evaluate_all('es=>es.every(e=>e.scrollWidth<=e.clientWidth+1&&e.scrollHeight<=e.clientHeight+1&&e.getBoundingClientRect().width>0&&e.getBoundingClientRect().height>0)')
  r['count']=len(titles)
  r['labels']=titles
  r['distinct_visible_labels']=len(set(titles))
  r['copy_label']=any('recovered' in t.lower() for t in titles)
  bodies=[]
  for j in range(rows.count()):
   rows.nth(j).click()
   bodies.append(stable(fr).input_value())
  r['reopened_recovery']=bodies.count(target)
  r['reopened_original']=mark in bodies
  r['errors']+=errors2
  return r
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-lcd-text','--disable-gpu'])
 report={}
 for f in sorted(out.glob('notes-*.html')):
  if len(sys.argv)>1 and not any(x in f.stem for x in sys.argv[1:]):continue
  for w in (390,1280):
   try:r=probe(b,f,w)
   except Exception as e:r=dict(inconclusive=str(e)[:265])
   report[f.stem+str(w)]=r
   print(f.stem,w,r,flush=True)
 b.close()
 (root/('notes-results.json' if len(sys.argv)==1 else 'double.json')).write_text(json.dumps(report,indent=2))
