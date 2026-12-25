from loomcheck import *
def capture(tab):
 a,b=tab(),tab()
 room(b,'Fitting')
 room(a,'Cutting')
 switch(a).click()
 field(a).fill('Thread 603')
 send(a)
 a.wait_for_timeout(700)
 initial=body(a)
 assert initial.count('Thread 603')==1,initial
 room(b,'Fitting') if 'fitting' not in body(b).lower() else None
 field(b).fill('Pattern 961')
 b.wait_for_timeout(950)
 stores=b.evaluate(get(root/'snapshot.js'))
 ctx=b.context
 a.close()
 b.close()
 pairs=[[v['name'],v['value']] for d in ctx.storage_state()['origins'] if d['origin']=='https://trial.invalid' for v in d['localStorage']]
 if stores:pairs.append(['__loom_records__',json.dumps(stores)])
 p=tab()
 room(p,'Fitting')
 draft=field(p).input_value()
 room(p,'Cutting')
 count=body(p).count('Thread 603')
 return dict(pairs=pairs,count=count,draft=draft)
def build():
 records=[]
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for model in ('sol','astra'):
   apps=[]
   states=[]
   for side in ('inline','atomic'):
    f=root/'valid'/('loom-'+model+'-'+side+'.html')
    if not f.with_suffix('.json').exists():continue
    d=read(f.with_suffix('.json'))
    assert d['prompt']==read(root/'exclusions.json')['expected'] and d['output']==hashlib.sha256(f.read_bytes()).hexdigest()
    state=f.with_suffix('.captured')
    if not state.exists():
     with application(b,f,1280) as (tab,errors):
      result=capture(tab)
      assert not errors,errors
      state.write_text(json.dumps(result,indent=2))
    save=read(state)
    print(f.name,save['count'],save['draft'],len(save['pairs']),flush=True)
    markup=render(get(f))
    if 'indexedDB.open' in markup:markup=markup.replace('</script>', '</script><script>'+get(root/'memory.js')+'</script>',1)
    apps.append(markup)
    states.append(save['pairs'])
   if len(apps)==2:
    records.append(dict(id='loom-'+model+'-shared',label='Overlap · '+str(len(records)+1),model=d['model'],apps=apps,saved=states,task='A stagehand queued “Thread 603” in Cutting. In another tab they typed “Pattern 961” in Fitting. Both tabs closed. Can you find both notes? Reconnect and make sure the queued note only appears once.'))
  b.close()
 assert len(records)==2
 s=get(source/'review.template.html').replace('58-v1','63-captured-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 63 · Saved').replace('round58.csv','round63-saved.csv')
 s=s.replace('Skill on ','Shared-state advice on ').replace('trial,model,skill,','trial,model,shared,')
 s=s.replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 s=s.replace('Both revisions start from the same generated draft. One gets general feedback and one also gets the skill’s checks.', 'Both sides start with browser records captured after a two-tab test. IndexedDB and local storage are simulated in this replay. No cross-tab notifications are replayed. One project had extra guidance for saving work in multiple tabs.').replace('Switching trials or restarting clears both apps.', 'Restarting restores the original snapshots.')
 (root/'Overlap.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
def test():
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for w in (390,1280):
   p=b.new_page(viewport=dict(width=w,height=850),offline=True)
   p.set_default_timeout(3600)
   errors=[]
   p.on('pageerror',lambda e:errors.append(str(e)[:100]))
   p.goto((root/'Overlap.html').as_uri())
   for i,m in enumerate(('sol','astra')):
    p.select_option('#trial',str(i))
    for j,l in enumerate('AB'):
     p.click('#solo'+l)
     arm=p.evaluate("j=>j===sides[index]?'atomic':'inline'",j)
     state=read(root/'valid'/('loom-'+m+'-'+arm+'.captured'))
     f=p.locator('iframe').nth(j).content_frame
     for label in ['Fitting','Cutting']:
      f.get_by_text(label,exact=True).first.click()
      p.wait_for_timeout(190)
      if label=='Fitting':assert field(f).input_value()==state['draft'],(m,w,arm)
      else:assert body(f).count('Thread 603')==state['count'],(m,w,arm)
   assert not errors,errors
   print('Verified',w)
   p.close()
  b.close()
if __name__=='__main__':build();test()
