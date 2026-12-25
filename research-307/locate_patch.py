from pathlib import Path
p=Path('scout.py')
s=p.read_text()
s=s[:s.index('def locate(p):')]+'''def locate(p):
 from component import measure
 c=p.locator('canvas:visible').first
 c.evaluate("c=>c.scrollIntoView({block:'center',behavior:'instant'})")
 p.wait_for_timeout(290)
 d=c.evaluate(measure)
 return [*d['center'][:2],d['total']] if d['center'] else None
'''+s[s.index('def scout('):]
p.write_text(s)
p=Path('bench.py')
s=p.read_text().replace('cases={','''def row(p,name,r):
 p.wait_for_timeout(840)
 r['before']=coords(p,name)
 sel=settings(name).get('row')
 if sel:t=p.locator(sel).first
 else:
  t=p.get_by_text(re.compile(r'\\biris\\b',re.I)).filter(visible=True).first
 if not t.count():
  r.update(ok=False,missing=True)
  return
 t.click(timeout=3500)
 r['focus']=p.evaluate('document.activeElement.tagName')
 r['picked']=coords(p,name)
 r['after']=press(p,name,'ArrowRight')
 r['moved']=change(r['picked'],r['after'],1)
 r['undo']=press(p,name,'Control+z')
 r['redo']=press(p,name,'Control+Shift+z')
 r['ok']=r['before']==r['picked']==r['undo'] and r['moved'] and r['redo']==r['after']
cases={''').replace("cases['title']=title","cases['title']=title\ncases['row']=row")
p.write_text(s)
