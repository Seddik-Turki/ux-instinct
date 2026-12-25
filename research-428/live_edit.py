from check import here
from probe import *
from identify import identify
url='http://127.0.0.1:48731/'+here.name[-3:]+'/Review'
revision='Revision' in sys.argv
if revision:url=url.replace('/Review','/Revision')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge',args=['--disable-accelerated-2d-canvas'])
 p=b.new_page(viewport={'width':1480,'height':850},screen={'width':1700,'height':970})
 p.set_default_timeout(30000)
 assert p.goto(url).ok
 dest=here/('older-edits' if revision else 'full-edits');dest.mkdir(exist_ok=True)
 for i in range(4):
  p.select_option('#trial',str(i));p.wait_for_timeout(650)
  for j,side in enumerate('AB'):
   p.click('#solo'+side)
   f=identify(p)
   n=f.stem
   path=dest/(f.parent.parent.name+'-'+n+'.json')
   if path.exists():continue
   cfg[n]=read(f.parent.parent/'selectors.json')[n]
   p.click('#both');p.wait_for_timeout(450)
   frame=p.locator('#panels iframe').nth(j)
   z=frame.element_handle().content_frame()
   r=dict(source=matches(f)['output'])
   def snap(k):
    p.wait_for_timeout(540)
    r[k]=dict(size=z.evaluate('[innerWidth,innerHeight]'),values=readall(z,n),pose=angles(z,n),overflow=z.evaluate('document.documentElement.scrollWidth-innerWidth'),sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=75)))
   for k,text in zip(fields,['Tin 13. ','Box 84. ','Hold 51.']):
    if k=='chat' and cfg[n].get('noChat'):continue
    t=show(z,n,k);t.click();t.press('Control+Home');p.keyboard.insert_text(text);p.wait_for_timeout(310)
   snap('split')
   p.get_by_role('button',name='Full screen '+side,exact=True).click()
   p.wait_for_function("document.fullscreenElement!==null")
   snap('full')
   t=show(z,n,'essay' if cfg[n].get('noChat') else 'chat');t.click();t.press('Control+End');p.keyboard.insert_text(' OK')
   snap('added')
   p.evaluate('document.exitFullscreen()')
   snap('back')
   assert r['split']['size']==r['back']['size'] and r['full']['size'][0]>r['split']['size'][0]
   r['ok']=r['split']['values']==r['full']['values'] and r['added']['values']==r['back']['values'] and (r['back']['values'][1].endswith(' OK') if cfg[n].get('noChat') else r['back']['values'][2]=='Hold 51. OK') and all(t in s for t,s in zip(['Tin 13.','Box 84.'],r['back']['values'])) and all(r[k]['pose']==r['split']['pose'] for k in ['full','added','back'])
   path.write_text(json.dumps(r))
   print(i,side,r['ok'],flush=True)
 b.close()


