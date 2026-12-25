import sys
from pathlib import Path
lab=Path(__file__).resolve().parent
sys.path.append(str(lab.parent/'research-488'))
from check import *
folder=lab/'panels';folder.mkdir(exist_ok=True)
modes={'text':'Synopsis first','scene':'Slider first'}
marker='Proof 24. '
def order(m):
 a,b=('label','left') if m=='text' else ('left','label')
 return [('start','label'),('first',a),('second',b),('undo1',b),('undo2',a),('redo1',a),('redo2',b),('reopen','label')]
def run_case(b,n,m):
 f=out/(n+'.html');path=folder/f'{n}.{m}.json'
 if path.exists():return
 r=dict(source=matches(f)['output'],mode=m)
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def visit():
   p=tab();p.bring_to_front();p.set_default_timeout(7000);p.wait_for_timeout(1150)
   show(p,n,'label').wait_for(state='visible')
   return p
  try:
   p=visit()
   for stage,k in order(m):
    if stage=='reopen':p.close();p=visit()
    if k=='left' and not locate(p,n,k).is_visible():p.locator('#tab-jacket').click()
    if k=='label' and not locate(p,n,k).is_visible():show(p,n,k)
    t=locate(p,n,k);t.wait_for(state='visible');t.focus()
    r[stage]={'target':k,'focus':t.evaluate('e=>e.ownerDocument.activeElement===e&&e.ownerDocument.hasFocus()')}
    assert r[stage]['focus'],stage
    if stage in ['first','second']:
     if k=='label':p.keyboard.press('Control+Home');p.keyboard.insert_text(marker)
     else:
      for _ in range(3):p.keyboard.down('ArrowRight');p.wait_for_timeout(105)
      p.keyboard.up('ArrowRight')
    elif stage.startswith('undo'):p.keyboard.press('Control+z')
    elif stage.startswith('redo'):p.keyboard.press('Control+Shift+z')
    p.wait_for_timeout(700)
    txt=locate(p,n,'label')
    if not txt.count() and n=='show1-sol-control':txt=p.locator('#editor')
    r[stage].update(text=val(txt),angles=angles(p,n),visible=t.is_visible(),image=sha(p.screenshot(path=path.with_suffix('.'+stage+'.jpg'),quality=78)))
   p.close()
  except Exception as e:r['issue']=str(e)[:310] or type(e).__name__
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,m,r.get('issue') or [(r[k]['text'].startswith(marker),r[k]['angles'][0]) for k,_ in order(m)],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   if n.endswith(('prior','control')):
    for m in modes:run_case(b,n,m)

