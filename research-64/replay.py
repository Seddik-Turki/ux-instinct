from editor import *
def collect():
 records=[]
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for model in ('sol','astra'):
   apps=[]
   states=[]
   for arm in ('control','guided'):
    f=out/f'proof-{model}-{arm}.html'
    if not f.with_suffix('.json').exists():break
    meta=matches(f)
    dest=f.with_suffix('.replay')
    if not dest.exists():
     with application(b,f,1280) as (tab,errors):
      r=dict(capture=True,errors=errors)
      concurrent(tab,r,1280)
      dest.write_text(json.dumps(r,indent=2))
    r=read(dest)
    print(f.stem,r.get('visible'),r.get('unchanged'),r.get('refreshed'),len(r.get('pairs',[])),flush=True)
    if not r.get('pairs') or r['errors']:break
    apps.append(render(get(f)))
    states.append(r['pairs'])
   if len(apps)==2:
    records.append(dict(id='proof-'+model+'-saved',model=meta['model'],label='Saved drafts · '+str(len(records)+1),apps=apps,saved=states,task='Two cooks edited the first word of Soup. Find “Stew 229” and “Roast 553” in the saved drafts. Close History and reopen the editor. Has the main recipe changed?'))
  b.close()
 if not records:return
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','64-history-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 64 · Saved').replace('round58.csv','round64-history.csv')
 s=s.replace('Skill on ','Guide on ').replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 s=s.replace('Both revisions start from the same generated draft. One gets general feedback and one also gets the skill’s checks.', 'Both sides start with browser storage captured after two tabs changed the same recipe. The project guide and portable skill were available on one side.').replace('Switching trials or restarting clears both apps.', 'Restart restores the saved versions.')
 (root/'History.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':collect()
