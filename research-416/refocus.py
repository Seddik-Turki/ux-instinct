import probe,inspect
src=inspect.getsource(probe.runone)
src=src.replace('if not history:',"""a['active']=p.evaluate("document.activeElement.tagName+' '+(document.activeElement.title||document.activeElement.id)")
   if not history:""").replace("snap('undo');p.keyboard.press('Control+Shift+z')","snap('undo');focus();p.keyboard.press('Control+Shift+z')")
exec(src,vars(probe))
with probe.sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in probe.cfg:
  path=probe.dest/(n+'.undo.json')
  if not path.exists():continue
  r=probe.read(path)
  if r['redo']['values'][:2]!=r['restored']['values'][:2]:
   probe.runone(b,n,'refocus')
   d=probe.read(probe.dest/(n+'.refocus.json'))
   print(n,d['undo']['active'],d['redo']['values'][:2]==d['restored']['values'][:2],flush=True)
 b.close()
