from common import *
class Instrument:
 def __init__(self,b):self.b=b
 def new_context(self,**options):
  c=self.b.new_context(**options)
  c.add_init_script(get(root/'measure.js'))
  return c
def measure(browser,f,width,path):
 with application(Instrument(browser),f,width) as (tab,errors):
  p=tab()
  result={'errors':errors}
  for k in ['perspective','top']:
   if k=='top':
    button=p.locator('button,[role=button]').filter(has_text=re.compile('top|overhead',re.I)).first
    if not button.count():
     result['missingTop']=True
     break
    button.click()
   p.wait_for_timeout(720)
   p.evaluate('scrollTo(0,0)')
   p.wait_for_timeout(200)
   d=p.evaluate(get(root/'bounds.js'))
   if k=='perspective':d['ink']=p.evaluate(get(root/'ink.js'))
   result[k]=d
   p.screenshot(path=path.with_name(path.name+'-'+k+'.jpg'),quality=88,full_page=True)
   print(path.name,k,len(d['warnings']),len(d['cut']),d['overflow'],len(d['narrow']),flush=True)
  path.write_text(json.dumps(result))
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('*.html')):
   if not f.with_suffix('.json').exists() or sys.argv[1] not in f.name:continue
   matches(f)
   for width in (390,600,1280):
    dest=f.with_suffix('.layout'+str(width))
    if dest.exists():continue
    measure(b,f,width,dest)
  b.close()

