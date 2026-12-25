from probe import *
groups={k:['start','drag','commit','undo','redo'] for k in ['left','right']}
groups.update(escape=['start','drag','interrupt','release','reload'],blur=['start','drag','interrupt','release','reload'],orbit=['start','turn','back'])
def capture(b,n,m):
 f=out/(n+'.html');path=dest/(n+'.'+m+'.json')
 if path.exists():return
 r=dict(source=matches(f)['output'],mode=m,app=n)
 with application(b,f,1280) as (tab,errors):
  r['errors']=errors
  p=tab();p.wait_for_timeout(770)
  def snap(k):
   p.wait_for_timeout(350)
   r[k]=dict(angles=angles(p,n),values=readall(p,n),focus=p.evaluate('document.activeElement.id||document.activeElement.tagName'),sha=sha(p.screenshot(path=path.with_suffix('.'+k+'.jpg'),quality=80)))
  try:
   for k,t in zip(fields,['Pearl foil. ','Fold twice. ','Proof 96.']):insert(p,n,k,t)
   ready(p,n)
   p.evaluate("""()=>{window.__events=[];for(const k of ['blur','focus','pointerdown','pointerup','pointercancel','lostpointercapture','keydown'])window.addEventListener(k,e=>{if(e.target===window||!['blur','focus'].includes(k))window.__events.push([k,e.isTrusted,e.key,e.pointerId,e.target.tagName])},true)}""")
   x,y,dx,dy=r['grip']=grips[n][m if m in ['left','right','orbit'] else 'right']
   if m=='orbit' and 'orbitMode' in cfg[n]:click(p,n,'orbitMode')
   p.mouse.move(x,y);snap('start')
   gesture(p,r['grip'],m=='orbit')
   if m=='orbit':
    snap('turn');gesture(p,[x+dx,y+dy,-dx,-dy]);snap('back')
   else:
    snap('drag')
    if m in ['left','right']:
     p.mouse.up();snap('commit');p.keyboard.press('Control+z');snap('undo');p.keyboard.press('Control+Shift+z');snap('redo')
    else:
     if m=='escape':p.keyboard.press('Escape')
     else:
      q=p.context.new_page();q.bring_to_front();q.wait_for_timeout(450);r['defocused']=p.evaluate('document.hidden && !document.hasFocus()');p.bring_to_front()
     snap('interrupt');p.mouse.move(x+1.25*dx,y+1.25*dy,steps=4);p.mouse.up();snap('release')
   r['events']=p.evaluate('window.__events')
   if m in ['escape','blur']:
    p.reload(timeout=15000);p.wait_for_timeout(750)
    if cfg[n].get('lazy'):show(p,n,'chat')
    snap('reload')
  except Exception as e:r['issue']=str(e)[:260]
 path.with_suffix('.issue' if 'issue' in r else '.json').write_text(json.dumps(r))
 print(n,m,r.get('issue') or [r[k]['angles'] for k in groups[m]],errors,flush=True)
if __name__=='__main__':
 from natural import browser
 with browser() as b:
  for n in grips:
   if sys.argv[1:] and n not in sys.argv[1:]:continue
   for m in groups:capture(b,n,m)


