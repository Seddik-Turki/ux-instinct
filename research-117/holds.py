from navigation import *
def exercise(tab,r,interrupt):
 p=setup(tab)
 name_button(p).click()
 a=r['initial']=coordinates(p)
 p.keyboard.down('ArrowRight')
 b=r['first']=coordinates(p)
 for _ in range(6):p.keyboard.down('ArrowRight')
 c=r['last']=coordinates(p)
 if interrupt:p.evaluate("window.dispatchEvent(new Event('blur'))")
 if not interrupt:p.keyboard.up('ArrowRight')
 end=r['release']=coordinates(p)
 r['repeat']=isolated(a,b) and isolated(a,c) and c[1][0]>b[1][0]>a[1][0]
 r['stable']=end==c
 d=r['undo']=key(p,'Control+z')
 r['grouped']=r['repeat'] and r['stable'] and d==a
 r['redo']=d!=c and key(p,'Control+Shift+z')==c
 first=r['tap1']=key(p,'ArrowLeft')
 second=r['tap2']=key(p,'ArrowLeft')
 back=r['back1']=key(p,'Control+z')
 start=r['back2']=key(p,'Control+z')
 r['taps']=isolated(c,first) and isolated(first,second) and first==back and start==c
 if interrupt:p.keyboard.up('ArrowRight')
 r['all']=r['grouped'] and r['redo'] and r['taps']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('stage*.html')):
  if not f.with_suffix('.json').exists():continue
  matches(f)
  for interrupt,ext in enumerate(['.hold','.holdblur']):
   dest=f.with_suffix(ext)
   if dest.exists():continue
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:exercise(tab,r,interrupt)
    except Exception as ex:r['issue']=repr(ex)[:170]
    dest.write_text(json.dumps(r))
    print(dest.name,r.get('repeat'),r.get('grouped'),r.get('redo'),r.get('taps'),r.get('issue'),flush=True)
 b.close()

