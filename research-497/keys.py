from check import *
folder=root/'keys';folder.mkdir(exist_ok=True)
with browser() as b:
 for n in sys.argv[1:] or cfg:
  f=out/(n+'.html')
  for k in ['Enter','Space']:
   path=folder/f'{n}.{k}.json'
   if path.exists():continue
   r=dict(source=matches(f)['output'],key=k)
   message='Rehearsal '+k+' 57'
   with application(b,f,1280) as (tab,errors):
    r['errors']=errors
    try:
     def visit():
      p=tab();p.bring_to_front();p.wait_for_timeout(1070);p.set_default_timeout(6000);show(p,n,'chat').wait_for(state='visible');return p
     p=visit()
     insert(p,n,'chat',message);p.wait_for_timeout(580)
     btn=locate(p,n,'send');btn.focus()
     r['focus']=btn.evaluate('e=>e.ownerDocument.activeElement===e')
     assert val(locate(p,n,'chat'))==message
     p.keyboard.press(k);p.wait_for_timeout(770)
     r['count']=locate(p,n,'log').inner_text().count(message)
     r['empty']=not val(locate(p,n,'chat'))
     r['image']=sha(p.screenshot(path=path.with_suffix('.jpg'),quality=76))
     p.close();p=visit()
     r['stored']=locate(p,n,'log').inner_text().count(message)
     r['cleared']=not val(locate(p,n,'chat'))
     r['pass']=r['focus'] and r['count']==r['stored']==1 and r['empty'] and r['cleared'] and not errors
    except Exception as exc:r['issue']=str(exc)[:300]
   path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
   print(n,k,r.get('issue',r.get('pass')),flush=True)
