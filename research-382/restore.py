from workflow import *
from concurrent.futures import ThreadPoolExecutor
folder=root/'restored'
folder.mkdir(exist_ok=True)
message='Does the mint arm clear the wall?'
note='Study in brass. '
def evaluate_path(tab,n,action,report,base):
 p=tab();p.set_default_timeout(5200);p.wait_for_timeout(730)
 def chat():return field(p,n,'chat')
 def snap(step):
  path=folder/(base+'.'+step+'.jpg')
  report[step]=sha(p.screenshot(path=path,quality=84))
 def load():
  p.reload(timeout=16000);p.wait_for_timeout(950)
 def count():return loc(p,n,'log').inner_text().count(text)
 original=value(field(p,n,'note'))
 write(p,field(p,n,'note'),note)
 write(p,chat(),message)
 assert value(chat())==message
 p.wait_for_timeout(770)
 report['storage']=saved(p)
 snap('written')
 load()
 t=chat()
 report['restored']=value(t)==message
 report['multiline']=t.evaluate('e=>e.tagName=="TEXTAREA"||e.isContentEditable')
 text=message
 assert not count()
 snap('restoredView')
 if not report['restored']:
  report['outcome']='Draft missing or changed'
  report['notes']=value(field(p,n,'note'))==note+original
  return
 t.click()
 if action=='edit':
  t.press('End')
  p.keyboard.insert_text(' Today.')
  p.wait_for_timeout(460)
  text+=' Today.'
  assert value(t)==text
 if action=='enter':t.press('Enter')
 else:
  k='send' if 'send' in cfg[n] else 'sendButton'
  if k not in cfg[n]:report['unavailable']=True
  elif not loc(p,n,k).is_enabled():report['disabled']=True
  else:act(p,n,k)
 p.wait_for_timeout(760)
 report.update(count=count(),cleared=not value(chat()),newline='\n' in value(chat()))
 snap('posted')
 load()
 t=chat()
 report.update(finalCount=count(),empty=not value(t),afterText=value(t))
 snap('reopened')
 report['notes']=value(field(p,n,'note'))==note+original
 report['ok']=report['count']==report['finalCount']==1 and report['cleared'] and report['empty']
 report['outcome']='Sent once' if report['ok'] else 'Multiline newline' if report['multiline'] and report['newline'] and not report['count'] else 'No button' if report.get('unavailable') else 'Button disabled' if report.get('disabled') else 'Send or persistence failed'
def run_case(args):
 study,n,action=args
 origin=root.parent/f'research-{study}'
 f=origin/'outputs'/(n+'.html')
 meta=matches(f)
 base=str(study)+'-'+n+'.'+action
 path=folder/(base+'.json')
 if path.exists():
  assert read(path)['source']==meta['output']
  return
 info=read(origin/'selectors.json')[n]
 cfg[n]=info
 report=dict(study=study,name=n,action=action,source=meta['output'])
 if info.get('fatal'):report.update(outcome='Startup failed')
 else:
  with sync_playwright() as pw:
   b=pw.chromium.launch(channel='msedge')
   with application(b,f,1280) as (tab,errors):
    report['errors']=errors
    try:evaluate_path(tab,n,action,report,base)
    except Exception as e:report['issue']=repr(e)[:180]
   b.close()
 path.write_text(json.dumps(report,indent=1))
 print(base,report.get('outcome'),report.get('notes'),report.get('issue'),flush=True)
if __name__=='__main__':
 study=int(sys.argv[1])
 sel=read(root.parent/f'research-{study}'/'selectors.json')
 tasks=[(study,n,a) for n in sel if (n.endswith('-nudge') or study==382) and (len(sys.argv)<3 or sys.argv[2] in n) for a in ['button','enter','edit']]
 with ThreadPoolExecutor(2) as pool:list(pool.map(run_case,tasks))
