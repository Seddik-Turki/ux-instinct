from finalstyle import *
out=Path('final');out.mkdir(exist_ok=True)
targets=['#openChat,#productions button','#mq-project-tabs button,.viewer-head button','#saveEdition','.projects .project']
rows=json.loads(Path('final.json').read_text())
with browser() as b:
 for f,p,errors in each(b):
  for w,h in [(375,800),(360,740),(350,700),(349,700),(320,640)]:
   p.set_viewport_size(dict(width=w,height=h))
   for sp in [False,True]:
    if sp:tag=p.add_style_tag(content=spacing)
    k=f.stem+'-'+str(w)+('-wide' if sp else '')
    if any(r['key']==k for r in rows):
     if sp:tag.evaluate('e=>e.remove()')
     continue
    def snap(side):
     p.wait_for_timeout(370)
     return [p.evaluate(geometry)['overflow'],sha(p.screenshot(path=out/(k+'-'+side+'.png')))]
    orig=snap('original')
    style=p.add_style_tag(content=patch(f))
    after=snap('repair')
    row=dict(key=k,before=orig[0],after=after[0],same=orig[1]==after[1])
    if w==320 and sp:
     p.set_default_timeout(2600)
     checks=[]
     for t in p.locator(targets[names.index(f.stem)]).all():
      if not t.is_visible():continue
      t.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})")
      p.wait_for_timeout(100)
      checks.append(t.evaluate("e=>{let r=e.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&e.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2))}"))
     row['hits']=checks
     p.reload(timeout=60000);p.add_style_tag(content=spacing+patch(f));p.wait_for_timeout(510)
     reached=[]
     for _ in range(48):
      p.keyboard.press('Tab')
      i=sliders(p).evaluate_all('es=>es.indexOf(document.activeElement)')
      if i<0:continue
      if i in reached:break
      reached.append(i);p.wait_for_timeout(220)
      a=angles(p);p.keyboard.press('ArrowRight');p.wait_for_timeout(225);m=angles(p)
      p.keyboard.press('ArrowLeft');p.wait_for_timeout(230)
      row['angle'+str(i)]=a[i]!=m[i] and a==angles(p) and a[1-i]==m[1-i]
      if len(reached)==2:break
     row['errors']=len(errors)
    else:
     style.evaluate('e=>e.remove()')
     if sp:tag.evaluate('e=>e.remove()')
    rows.append(row)
    print(row,flush=True)
    Path('final.json').write_text(json.dumps(rows,indent=1))


