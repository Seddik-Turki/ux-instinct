from extra import *
def test_case(tab,prefix):
 p=tab()
 edit=p.locator('textarea').first
 initial=edit.input_value()
 assert initial.lower().count('blue glass')==2
 if prefix:
  edit.focus()
  edit.press('Control+Home')
  p.keyboard.insert_text(prefix)
  p.wait_for_timeout(2100)
 before=prefix+initial
 assert edit.input_value()==before
 i=before.lower().rfind('blue glass')
 expected=before[:i]+'cobalt glass'+before[i+10:]
 accept=p.get_by_role('button',name=re.compile('accept',re.I))
 def matching():
  return [btn for btn in accept.all() if btn.evaluate("b=>/cobalt glass/i.test((b.closest('.suggestion')||b.parentElement.parentElement).innerText)")]
 def accepted():
  return edit.input_value()==expected and accept.count()==1 and not matching()
 assert len(matching())==1,(len(matching()),accept.count())
 matching()[0].click()
 p.wait_for_timeout(300)
 r=dict(correct_text=edit.input_value()==expected,decision=accepted(),remaining=accept.count(),focus=p.evaluate('document.activeElement.tagName'))
 if prefix:
  p.wait_for_timeout(1500)
  p.reload()
  p.wait_for_timeout(340)
  r['reopened_text']=edit.input_value()==expected
  r['reopened_status']=accepted()
 else:
  p.keyboard.press('Control+z')
  p.wait_for_timeout(230)
  r['undo_text']=edit.input_value()==before
  r['undo_proposal']=len(matching())==1 and accept.count()==2
  if r['undo_text'] and r['undo_proposal']:
   p.keyboard.press('Control+Shift+z')
   p.wait_for_timeout(220)
   r['redo']=accepted()
 p.close()
 return r
if __name__=='__main__':
 import sys
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('errata-*.html')):
   if len(sys.argv)>1 and not any(s in f.stem for s in sys.argv[1:]):continue
   results={}
   for w in [390,1280]:
    ws=results[w]={}
    for name,prefix in [('immediate',''),('saved','On loan. ')]:
     with application(b,f,w) as (tab,errors):
      try:r=test_case(tab,prefix)
      except Exception as e:r={'inconclusive':str(e)[:120]}
      r['errors']=errors
      ws[name]=r
    print(f.stem,w,ws,flush=True)
   (root/(f.stem+'-checks.json')).write_text(json.dumps(results,indent=2))
  b.close()
