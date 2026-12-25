"""Check same-session recovery, clean rehydration and blocked storage independently."""
from gallery import *
from playwright.sync_api import sync_playwright
import sys
values={'title':'Second Tide','director':'Test Crew','country':'Testland','runtime':'19','email':'crew@example.invalid','synopsis':'A silent shoreline at dawn.'}
screen={'language':'English','subtitles':'None','needs':'Allow two extra minutes for sound.'}
def mount(ctx,f,width,storage=None,denied=False):
 p=ctx.new_page()
 p.set_default_timeout(6200)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)[:110]))
 p.goto((root/'harness.html').as_uri())
 p.set_content('<iframe style="position:fixed;inset:0;width:100%;height:100%;border:none" sandbox="allow-scripts allow-forms"></iframe>')
 src=wrap(f.read_text(encoding='utf8'))
 if storage is not None:
  payload=json.dumps(storage).replace('<',r'\u003c')
  src=src.replace('const m=new Map();','const m=new Map('+payload+');',1)
 if denied:src=src.replace('m.set(String(k),String(v))','(()=>{throw new DOMException("Storage full","QuotaExceededError")})()',1)
 p.locator('iframe').evaluate('(e,source)=>{e.srcdoc=source}',src)
 p.wait_for_timeout(260)
 frame=p.frames[-1]
 return p,frame,errors
def start(fr):
 if not fr.locator('article').count():fr.locator('#entriesNav,#list').click()
def entries(fr):return sorted(fr.locator('article h3').all_text_contents())
def fill(fr,d):
 for name,value in d.items():fr.locator('#'+name+',[name='+name+']').fill(value)
def resume(fr):
 fr.locator('article').filter(has_text=values['title']).locator('button').first.click()
def saved(fr):
 return fr.evaluate("()=>Array.from({length:localStorage.length},(_,i)=>[localStorage.key(i),localStorage.getItem(localStorage.key(i))])")
def state(fr):
 stage=fr.locator('#format,[name=format]').is_visible()
 return dict(screening_step=stage,answers=stage and all(fr.locator('#'+name+',[name='+name+']').input_value()==value for name,value in screen.items()) and fr.locator('#format,[name=format]').input_value()=='DCP',active_field=fr.evaluate("document.activeElement.id || document.activeElement.tagName"))
def check(ctx,f,w):
 p,fr,errors=mount(ctx,f,w)
 start(fr)
 old=entries(fr)
 assert len(old)==2,old
 p.screenshot(path=out/(f.stem+str(w)+'.png'))
 r={'errors':errors,'overflow':fr.evaluate('document.documentElement.scrollWidth>innerWidth')}
 fr.get_by_role('button',name=re.compile('new film',re.I)).click()
 fill(fr,values)
 fr.get_by_role('button',name=re.compile('Continue',re.I)).click()
 fr.locator('#format,[name=format]').select_option(label='DCP')
 fill(fr,screen)
 fr.get_by_role('button',name=re.compile('Save draft',re.I)).click()
 p.wait_for_timeout(380)
 snapshot=saved(fr)
 if not fr.locator('article').count():fr.locator('#entriesNav,#list').click()
 r['sample_titles_and_count']=entries(fr)==sorted(old+[values['title']])
 resume(fr)
 r['list_resume']=state(fr)
 if r['list_resume']['screening_step']:
  fr.get_by_role('button',name=re.compile('Back',re.I)).first.click()
  r['first_step']=all(fr.locator('#'+name+',[name='+name+']').input_value()==v for name,v in values.items())
 p.close()
 p,fr,err2=mount(ctx,f,w,snapshot)
 start(fr)
 r['rehydrated_titles']=entries(fr)==sorted(old+[values['title']])
 if r['rehydrated_titles']:
  resume(fr)
  r['rehydrated']=state(fr)
 r['rehydration_errors']=err2
 p.close()
 p,fr,err3=mount(ctx,f,w,denied=True)
 r['storage_errors']=err3
 if fr.get_by_role('button',name=re.compile('new film',re.I)).count():
  fr.get_by_role('button',name=re.compile('new film',re.I)).click()
  fill(fr,values)
  fr.get_by_role('button',name=re.compile('Save draft',re.I)).click()
  p.wait_for_timeout(280)
  r['storage_warning']=bool(re.search(r'unable|could not|couldn.t|not saved|failed|full|unavailable|is disabled|can.t save|cannot save|not available|only in memory|not persist|not be saved|not stored|temporary|in this tab|session only',fr.locator('body').inner_text(),re.I))
  r['retained']=fr.locator('#title,[name=title]').is_visible() and fr.locator('#title,[name=title]').input_value()==values['title']
 p.close()
 return r
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge',args=['--disable-lcd-text','--disable-gpu'])
  res={}
  for f in sorted(out.glob('resume-*.html')):
   for width in (390,1280):
    ctx=b.new_context(viewport=dict(width=width,height=860),offline=True)
    try:r=check(ctx,f,width)
    except Exception as e:r={'inconclusive':str(e)[:250]}
    res[f.stem+str(width)]=r
    if width==390 or 'inconclusive' in r:print(f.stem,width,r,flush=True)
    ctx.close()
  b.close()
  (root/'form-results.json').write_text(json.dumps(res,indent=2))
