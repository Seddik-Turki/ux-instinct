from common import *
def vals(p,f):
 p.wait_for_timeout(135)
 t=p.locator('body').inner_text()
 data=re.findall(r'(?<![\d.])(\d+(?:\.\d+)?)\s*(?:cm|inches|in\b|mm|″|")',t,re.I)
 if f.stem=='rack2-sol-control':data=data[::3]
 if f.stem=='rack2-astra-revised':data=data[1::2]
 return [float(x) for x in data[:3]]
def runone(tab,r,f,points):
 x,y,xx,yy=points
 def h():
  v=vals(p,f)
  assert len(v)==3,v
  return v
 def grab(delta):
  p.mouse.move(x,y)
  p.mouse.down()
  p.mouse.move(x,y+delta,steps=8)
 def key(combo):
  p.keyboard.press(combo)
  return h()
 def isolated(v):
  return v[0]==a[0] and v[2]==a[2] and v[1]!=a[1]
 p=tab()
 p.wait_for_timeout(510)
 a=r['initial']=h()
 grab(-29)
 p.mouse.up()
 b=r['moved']=h()
 r['drag']=isolated(b)
 if r['drag']:
  r['afterUndo']=key('Control+z')
  r['undo']=r['afterUndo']==a
  if r['undo']:r['redo']=key('Control+Shift+z')==b
  p.close()
  p=tab()
  p.wait_for_timeout(510)
  grab(-29)
  p.mouse.up()
  assert h()==b
  def action(label):
   btn=p.get_by_role('button',name=re.compile(label,re.I)).first
   if btn.count() and btn.is_visible() and btn.is_enabled():
    btn.click()
    return h()
  u=action('undo')
  if u is not None:
   r['buttonUndo']=u==a
   if u==a:r['buttonRedo']=action('redo')==b
  p.close()
  p=tab()
  p.wait_for_timeout(510)
  if r['undo'] or r.get('buttonUndo'):
   grab(-29)
   p.mouse.up()
   if r['undo']:key('Control+z')
   else:action('undo')
  assert h()==a
  grab(32)
  r['preview']=h()
  key('Escape')
  p.mouse.move(x,y+48)
  p.mouse.up()
  r['escaped']=h()
  r['escape']=isolated(r['preview']) and r['escaped']==a
  if r['escape'] and (r.get('redo') or r.get('buttonRedo')):
   r['branch']=(key('Control+Shift+z') if r.get('redo') else action('redo'))==b
  p.close()
  p=tab()
  p.wait_for_timeout(510)
  grab(-29)
  p.mouse.up()
  assert h()==b
  try:
   c=p.locator('canvas').first
   for view in ['front','corner','reset']:
    p.get_by_role('button',name=re.compile(view,re.I)).first.click(timeout=1100)
    p.wait_for_timeout(650)
    r[view]=h()
    r[view+'Image']=sha(c.screenshot())
   r['camera']=r['frontImage']!=r['cornerImage'] and all(r[v]==b for v in ['front','corner','reset'])
  except Exception as e:r['cameraIssue']=str(e)[:90]
  p.close()
  p=tab()
  p.wait_for_timeout(510)
  grab(-min(y-20,320))
  p.mouse.up()
  z=r['limit']=h()
  r['bounded']=isolated(z) and min(a)<z[1]<max(a)
 p.close()
 p=tab()
 p.wait_for_timeout(510)
 client=p.context.new_cdp_session(p)
 def touch(t,*pts):
  client.send('Input.dispatchTouchEvent',dict(type='touch'+t,touchPoints=[dict(x=X,y=Y,id=i+1) for i,(X,Y) in enumerate(pts)]))
 touch('Start',(x,y))
 for d in [8,16,24,32]:touch('Move',(x,y+d))
 first=r['touch1']=h()
 r['touch']=isolated(first)
 touch('Start',(x,y+32),(xx,yy))
 for d in [8,16,24,32]:touch('Move',(x,y+32),(xx,yy+d))
 second=r['touch2']=h()
 if r['touch']:r['secondSafe']=second in [first,a]
 p.mouse.move(xx,yy)
 p.mouse.down()
 p.mouse.move(xx,yy+25,steps=4)
 p.mouse.up()
 r['foreignRelease']=h()
 if r['touch']:r['releaseSafe']=r['foreignRelease'] in [first,a]
 touch('Cancel')
 r['cancelled']=h()
 if r['touch']:r['touchCancel']=r['cancelled']==a
 p.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for name,pts in read(root/'points.json').items():
   f=out/(name+'.html')
   if f.with_suffix('.result').exists():continue
   matches(f)
   with application(b,f,1280) as (tab,errors):
    r=dict(errors=errors)
    try:runone(tab,r,f,pts)
    except Exception as e:r['issue']=str(e)[:140] or type(e).__name__
    print(name,{k:v for k,v in r.items() if 'Image' not in k},flush=True)
    f.with_suffix('.result').write_text(json.dumps(r,indent=2))
  b.close()



