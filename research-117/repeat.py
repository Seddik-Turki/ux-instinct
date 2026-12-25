from navigation import *
def check(tab,r):
 p=setup(tab)
 name_button(p).click()
 a=r['initial']=coordinates(p)
 p.keyboard.down('ArrowRight')
 b=r['first']=coordinates(p)
 for _ in range(6):p.keyboard.down('ArrowRight')
 p.keyboard.up('ArrowRight')
 c=r['last']=coordinates(p)
 r['repeat']=isolated(a,c) and c[1][0]>b[1][0]>a[1][0]
 d=r['oneUndo']=key(p,'Control+z')
 r['grouped']=r['repeat'] and d==a
 r['partial']=r['repeat'] and isolated(a,d) and d!=c
 r['redo']=d!=c and key(p,'Control+Shift+z')==c
 t=p.locator('input:not([type]):visible,input[type=text]:visible,textarea:visible,[contenteditable=true]:visible').first
 if not t.count():
  p.get_by_role('button',name=re.compile('edit|rename',re.I)).first.click(timeout=2200)
 t.focus(timeout=2500)
 t.press('Control+End')
 p.keyboard.insert_text(' Fine')
 start=coordinates(p)
 t.press('ArrowLeft')
 t.press('Shift+ArrowLeft')
 p.keyboard.insert_text('X')
 r['name']=t.evaluate('e=>e.value??e.innerText')
 r['caret']=r['name'].endswith(' FiXe') and coordinates(p)==start
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*.html')):
  dest=f.with_suffix('.repeat')
  if dest.exists() or not f.with_suffix('.json').exists():continue
  matches(f)
  with application(b,f,1280) as (tab,errors):
   r=dict(errors=errors)
   try:check(tab,r)
   except Exception as exc:r['issue']=repr(exc)[:160]
   dest.write_text(json.dumps(r))
   print(f.stem,{k:v for k,v in r.items() if type(v)==bool or k=='issue'},flush=True)
 b.close()
