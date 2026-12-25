from common import *
records=[]
for m in models:
 name='stall-'+m.split('-')[-1]
 files=[out/(name+'-'+a+'.html') for a in ('control','inline')]
 apps=[]
 for f in files:
  matches(f)
  apps.append(render(get(f)))
 records.append(dict(id=name,model=m,label='Arcade · '+str(len(records)+1),apps=apps,task='Use Solo. Drag the red counter, release, then press Ctrl+Z. Start another move and press Escape while still dragging. Release, then press Ctrl+Shift+Z. Did the first move return? Orbit the scene using its controls, move the counter again and reset the camera. Check whether it stayed put.'))
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','85-arcade-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 85 · Arcade').replace('round58.csv','round85.csv')
s=s.replace('Skill on ','Candidate on ').replace('trial,model,skill','trial,model,candidate')
note='Both sides received the same design brief. The candidate also received automatically selected inline guidance. These are unedited apps. Use Solo for a larger scene. Reopen resets a scene without local storage.'
s=re.sub(r'<small>Both revisions.*?</small>','<small>'+note+'</small>',s)
(root/'Review.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
q=get(root.parent/'research-67/qa.py').replace('from verified import *','from gestures import *')
q=q[:q.index("   f.get_by_role('button',name='Ruby'")]+"""   c=canvas(f)
   c.scroll_into_view_if_needed()
   p.wait_for_timeout(300)
   a=sample(f)
   x,y=a[0]
   p.mouse.move(x,y)
   p.mouse.down()
   p.mouse.move(x+24,y+10,steps=6)
   p.mouse.up()
   p.wait_for_timeout(220)
   z=sample(f)
   print(w,k,d(a,z),others(a,z),flush=True)
   assert d(a,z)>5 and others(a,z)<=3,(w,k,a,z)
   f.locator('body').evaluate('e=>e.dataset.old=1')
   p.click('[data-reopen="'+side+'"]')
   f.locator('body:not([data-old]) canvas').first.wait_for(state='attached')
   p.wait_for_timeout(270)
   assert c.is_visible()
"""+q[q.index("  p.click('#behavior"):]
(root/'qa.py').write_text(q,encoding='utf8')
