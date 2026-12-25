from verify import *
def capture(f,b):
 dest=f.with_suffix('.saved')
 if dest.exists():return read(dest)
 with application(b,f,1280) as (tab,errors):
  p=tab()
  prepare(p)
  p.wait_for_timeout(700)
  pairs=p.evaluate('Object.entries(localStorage)')
  q=reopen(tab,p,0)
  before=state(q)
  resume(q)
  resumed=state(q)
  q.keyboard.type('blue')
  after=state(q)
  data=dict(pairs=pairs,before=before,resumed=resumed,after=after,errors=errors)
  assert not errors
  dest.write_text(json.dumps(data,indent=2))
  return data
def collect(b):
 records=[]
 for k,m,a in [plan[i] for i in (2,6,5,1)]:
  base=k+'-'+m.split('-')[-1]
  apps=[];states=[]
  for arm in ['control','guided']:
   f=out/(base+'-'+arm+'.html')
   if not f.with_suffix('.json').exists():break
   meta=matches(f)
   r=capture(f,b)
   print(f.stem,len(r['pairs']),r['resumed']['ranges'],r['after']['values'],flush=True)
   apps.append(render(get(f)))
   states.append(r['pairs'])
  if len(apps)==2:
   records.append(dict(id=base+'-saved',model=m,label='On return · '+str(len(records)+1),apps=apps,saved=states,task='You selected “green” in the entry “Clay forms 781” before closing the tab. Use Continue draft and choose that entry if asked. Without clicking in the text, type blue. Did it replace only the selected word? Restart and try a different cursor position.'))
 if not records:return
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','65-return-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 65 · Return').replace('round58.csv','round65-return.csv')
 s=s.replace('Skill on ','Guide on ').replace('trial,model,skill','trial,model,guide').replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 s=s.replace('Both revisions start from the same generated draft. One gets general feedback and one also gets the skill’s checks.', 'Both sides start with browser storage captured after the same edit. The project guide and portable skill were available on one side.').replace('Switching trials or restarting clears both apps.', 'Restart restores the saved versions.')
 (root/'Return.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  collect(b)
  b.close()
