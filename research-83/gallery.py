from probe import *
here=root
for page in ('Review','Interrupted'):
 records=[]
 for other in ['guided','control']:
  for m in models:
   name='folio-'+m.split('-')[-1]
   fs=[root.parent/'research-82/outputs'/(name+'-'+other+'.html'),out/(name+'-inline.html')]
   if not all(f.with_suffix('.restored').exists() for f in fs):continue
   states=[]
   for f in fs:
    matches(f)
    d=read(f.with_suffix('.restored'))
    assert not d.get('review') and not d['errors']
    states.append(d['during'] if page=='Interrupted' else [])
   task='Edit Salt Line, save a version and edit again. Switch to Low Light, change it and switch back. Try Undo and Reopen. Check both manuscripts and your saved version.'
   if page=='Interrupted':task='The writer added “Note: ” to Salt Line, then started converting みなと into 港. The editor closed before confirmation. Check which text was restored. Keep writing and try Reopen.'
   records.append(dict(id=name+'-'+other,model=m,label='Quire · '+str(len(records)+1),task=task,apps=[render(get(f)) for f in fs],saved=states))
 assert len(records)==4
 s=get(here.parent/'research-58/review.template.html')
 s=s.replace('58-v1','83-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 83 · '+page).replace('round58.csv','round83-'+page+'.csv')
 s=s.replace('Skill on ','Candidate on ').replace('trial,model,skill','trial,model,candidate').replace('renderFrame(f,src,[])','renderFrame(f,src,r.saved[i===sides[index]?1:0])')
 note='Same brief, independent designs. The candidate received inline guidance. The other side used a deferred command in pairs 1–2 and the brief alone in pairs 3–4. Designs repeat. Storage is isolated by frame. Restart restores the starting state.'
 if page=='Interrupted':note+=' Each app starts with the data it saved during a browser composition test.'
 s=re.sub(r'<small>Both revisions.*?</small>','<small>'+note+'</small>',s)
 (here/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
q=get(root.parent/'research-80/qa.py').replace('(here/page)','(root/page)').replace('Revision.html','Interrupted.html').replace('check(b,w,page,2)','check(b,w,page,4)')
q=q[:q.index('   keys=')]+"""   name,other,slot=k.rsplit('-',2)
   src=out/(name+'-inline.restored') if slot=='guided' else root.parent/'research-82/outputs'/(name+'-'+other+'.restored')
   r=read(src)
   x=field(f)
   assert x.input_value()==r['start' if page=='Review.html' else 'duringText'],(page,k)
   x.focus()
   p.keyboard.press('Control+Home')
   p.keyboard.insert_text('June 314 ')
   p.wait_for_timeout(1300)
   f.locator('body').evaluate('e=>e.dataset.old=1')
   p.click('[data-reopen="'+side+'"]')
   f.locator('body:not([data-old]) textarea').first.wait_for(state='attached')
   p.wait_for_timeout(350)
   assert field(f).input_value().startswith('June 314 '),(page,k)
"""+q[q.index("  p.click('#behavior"):]
(here/'qa.py').write_text(q,encoding='utf8')


