from pathlib import Path
src=Path('../research-126')
def move(n,s):Path(n).write_text(s,encoding='utf8')
for n in 'common exercise probe supplement traverse queued workflow scale twotabs movement rapid inspect_ui opaque layout scan select_app compare replay.js replay.html check_sequence ballot_test live live_send samples preview child-storage.js report summary'.split():
 if '.' not in n:n+='.py'
 s=(src/n).read_text(encoding='utf8')
 s=s.replace("import frames\n","").replace(" if key=='send' and name=='show1-astra-nudge':return p.frame_locator('.chatFrame:visible').first.locator('#send')"," if sel.startswith('inside:'):\n  _,frame,button=sel.split('|')\n  return p.frame_locator(frame+':visible').first.locator(button).first")
 if n=='live.py':
  s=s[:s.index('for app,c')]+s[s.index('def try_panel'):]
  s=s.replace("switch('#recipeTab')","switch('#jobTab')")
 if n=='opaque.py':s=s.replace('*nudge.html','show*.html')
 if n=='scan.py':s=s.replace('ingredient|quantit','price|total|cost|quote|paper|note|message|quantit')
 if n in ['compare.py','report.py','ballot_test.py','check_sequence.py','live.py','live_send.py']:s=s.replace('126','128')
 if n in ['compare.py','report.py','samples.py','replay.html','replay.js']:
  s=s.replace('Culture Club','Inkroom').replace('Ember Loaf','Tide Pool').replace('Back to loaf','Back to first job').replace('Recipe editing','Job editing').replace('Recipe notebook','Print jobs').replace('switch recipes','switch jobs').replace('Switch recipes','Switch jobs').replace('Yield','Quantity').replace('yield','quantity').replace('the method','the notes').replace('Method edit','Notes edit').replace('Method only','Notes only').replace('Method across','Notes across').replace('Method edited','Notes edited').replace('Undo method','Undo notes').replace('Redo method','Redo notes').replace('Save method','Save notes').replace('saving method','saving notes').replace('Empty method','Empty notes').replace('ingredient amounts','the quoted price').replace('Ingredient check','Price check').replace('’s method','’s notes').replace('recipe and draft','job and draft')
 if n=='report.py':
  s=s[:s.index('The 2.17.22')]+"""The hook returned guidance about independent editing, queue delivery, persistence and native numeric inputs. The local harness supplied that text inline for the four assisted builds. This tests routing and generated behavior. It does not test whether a hosted client discovers installed skills. The original prompt and both arms were frozen before generation.

History requires undoing notes first after typing in chat, undoing chat and redoing both in the same order. Each step checks both fields and focus. Modal-only editors are excluded from simultaneous tests and cannot demonstrate the combined endpoint. Arrow checks require the price to change with Up and revert with Down while chat and focus stay intact. They do not certify accounting accuracy. Reopen in the gallery restores isolated simulated storage. The two-tab recordings use real browser tabs on the original standalone files.

"""+s[s.rindex('"""+get(root/'):];s=s.replace('Culture-128','Inkroom-128').replace("root/'original-live.json',","root/'before-route.json',")
 move(n,s)
if not Path('selectors.json').exists():move('selectors.json','{}')


