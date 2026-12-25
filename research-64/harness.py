from study import *
sys.path.insert(0,str(root.parent/'research-58'))
from extra import application,sync_playwright
from buildreview import render
import csv,io
from PIL import Image,ImageChops
def matches(f):
 meta=read(f.with_suffix('.json'))
 key=meta['app']
 assert meta['output']==sha(f.read_bytes())
 assert meta['prompt']==read(root/'freeze.json')['prompts'][key]==sha(prompt(key).encode())
 assert f.stem==key+'-'+meta['model'].split('-')[-1]+'-'+meta['arm']
 return meta
def build():
 tasks={'proof':'Accept the proposal. Check which sentence changed. Try undo and redo. Edit the other recipe, then return. Inspect a previous version and see if viewing it changes your current work.','orbit':'Pick the small red dial. Spread the parts and try picking it again. Fit the selected dial. Start an orbit, interrupt it, then reset the view. Focus the model and try F twice.'}
 items=[]
 for k,m,a in plan:
  if a!='control':continue
  base=k+'-'+m.split('-')[-1]
  docs=[]
  for arm in ['control','guided']:
   f=out/(base+'-'+arm+'.html')
   if not f.with_suffix('.json').is_file() or not f.is_file():break
   matches(f)
   docs.append(render(get(f)))
  if len(docs)==2:
   items.append(dict(id=base,label=('Proof' if k=='proof' else 'Side A')+' · '+str(len(items)+1),model=m,task=tasks[k],apps=docs))
 if not items:return
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','64-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 64').replace('round58.csv','round64.csv')
 s=s.replace('Both revisions start from the same generated draft. One gets general feedback and one also gets the skill’s checks.', 'Both sides started from the same page and task. One ran with the portable skill and short project guide, the other without either. A revealed label identifies the setup only.').replace('Skill on ','Guide on ')
 tmp=root/'Review.tmp'
 tmp.write_text(s.replace('__RECORDS__',json.dumps(items).replace('<',r'\u003c')),encoding='utf8')
 tmp.replace(root/'Review.html')
 print('Blind pairs',len(items),flush=True)
def suite(b,f,tests,widths=(390,1280)):
 matches(f)
 rows={}
 for w in widths:
  row=rows[w]={}
  with application(b,f,w) as (tab,errors):
   p=tab()
   p.wait_for_timeout(520)
   row['initial']=dict(errors=errors,buttons=p.locator('button:visible').count(),overflow=p.evaluate('document.documentElement.scrollWidth>innerWidth'))
   p.screenshot(path=f.parent/(f.stem+'-'+str(w)+'.png'))
  for test in tests:
   item=row[test.__name__]={}
   try:
    with application(b,f,w) as (tab,errors):
     item['errors']=errors
     test(tab,item,w)
   except Exception as exc:item['review']=str(exc)[:210]
  print(f.stem,w,[(k,v.get('review',v.get('errors'))) for k,v in row.items() if v.get('review') or v.get('errors')],flush=True)
 return rows
if __name__=='__main__':build()
