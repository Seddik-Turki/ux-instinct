from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-427'))
from probe import *
from natural import browser
store=here/'trials'
groups={'mixed':['start','story','notes','fold','send','return','reopen','thread'],'draft':['first','inherit','sent','return','later','undo','again','redo','reopen'],'fold':['start','left','before','right','return','undo','redo','reopen']}
def run(b,n,m):
 f=out/(n+'.html');path=store/(n+'.'+m+'.json')
 if path.exists():return
 r=dict(source=matches(f)['output'],app=n,mode=m,focus=[])
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  def openpage():
   p=tab();p.bring_to_front();p.wait_for_timeout(810);return p
  def front(p):
   p.bring_to_front();p.wait_for_timeout(730)
   r['focus'].append([q.evaluate('document.hidden') for q in p.context.pages])
  def snap(p,k,chapter=None):
   if chapter:show(p,n,chapter)
   p.wait_for_timeout(700)
   r[k]=dict(image=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=77)),angles=angles(p,n),texts=readall(p,n),sent=locate(p,n,'log').text_content().count('Order 84'))
  def fold(p,k):
   show(p,n,'chat');ready(p);gesture(p,grips[n][k])
  def send(p):
   show(p,n,'chat')
   if locate(p,n,'send').is_disabled() and not cfg[n].get('enterFallback'):
    r['blocked']=True;return
   click(p,n,'send')
  try:
   a=openpage()
   if m=='draft':
    insert(a,n,'chat','Order 84');snap(a,'first')
    c=openpage();snap(c,'inherit','chat')
    if r['inherit']['texts'][2]=='Order 84':
     send(c);snap(c,'sent');front(a);snap(a,'return','chat')
     t=show(a,n,'chat');t.click();t.press('End');a.keyboard.insert_text('Next 95');snap(a,'later')
     for k,key in [('undo','Control+z'),('again','Control+z'),('redo','Control+Shift+z')]:
      a.keyboard.press(key);snap(a,k)
    else:r['unavailable']=True
   else:
    c=openpage();front(a);snap(a,'start')
    if m=='mixed':
     insert(a,n,'label','Story 71. ');snap(a,'story')
     front(c);insert(c,n,'essay','Notes 82. ');snap(c,'notes')
     front(a);fold(a,'left');snap(a,'fold')
     front(c);insert(c,n,'chat','Order 84');send(c);snap(c,'send')
     front(a);snap(a,'return','label')
    elif m=='fold':
     fold(a,'left');snap(a,'left')
     front(c);snap(c,'before');fold(c,'right');snap(c,'right')
     front(a);snap(a,'return');a.keyboard.press('Control+z');snap(a,'undo')
     a.keyboard.press('Control+Shift+z');snap(a,'redo')
   c.close();a.close()
   q=openpage();snap(q,'reopen','chat' if m=='draft' else 'label')
   if m=='mixed':
    q.set_default_timeout(2000)
    click(q,n,'versions')
    r['versions']=q.locator('body').inner_text()
    q.screenshot(path=path.with_suffix('.history.jpg'))
    btn=q.locator('.edition').filter(has_text='Other tab draft').locator('button')
    if btn.count():
     btn.first.click();snap(q,'restore','label')
  except Exception as e:r['issue']=str(e)[:270]
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,m,r.get('issue') or r.get('unavailable') or r['reopen']['angles'],errors[:1],flush=True)
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or cfg:
   run(b,n,'mixed')

