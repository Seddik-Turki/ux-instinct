from workflow import *
def trial(tab,n,r):
 p=tab();p.wait_for_timeout(850)
 act(p,n,'home')
 t=field(p,n,'note')
 writing=' '.join('Line '+str(i)+' follows a path between the garden and the workshop.' for i in range(95))
 write(p,t,writing+' ')
 p.wait_for_timeout(720)
 t.press('Control+Home')
 # Selection made through native keystrokes so the app gets normal events.
 for _ in range(38):t.press('ArrowDown')
 t.press('Home')
 t.press('Shift+End')
 p.wait_for_timeout(580)
 def record(k):
  t=field(p,n,'note')
  v=t.evaluate("""e=>{
   const range=e.ownerDocument.getSelection();
   let a,b,word;
   if('selectionStart' in e){
    a=e.selectionStart;b=e.selectionEnd;word=e.value.slice(a,b)
   }else if(range.rangeCount && e.contains(range.anchorNode)){
    const pre=e.ownerDocument.createRange();
    pre.selectNodeContents(e);pre.setEnd(range.getRangeAt(0).startContainer,range.getRangeAt(0).startOffset);
    a=pre.toString().length;word=range.toString();b=a+word.length
   }
   const scroll=[];
   for(let node=e;node;node=node.parentElement){
    if(node.scrollHeight>node.clientHeight+2)scroll.push([node.tagName,node.scrollTop,node.clientHeight])
   }
   return {a,b,word,scroll,focused:e.ownerDocument.activeElement===e}
  }""")
  v['kept']=writing in value(t)
  v['outer']=p.evaluate('scrollY')
  r[k]=v
  p.screenshot(path=out/(n+'.'+k+'.jpg'),quality=79)
  return v
 a=record('lineBefore')
 if not a.get('word') or a.get('a',0)<120 or not a['kept']:
  r['unavailable']=True;return
 act(p,n,'other')
 p.wait_for_timeout(330);act(p,n,'home')
 p.wait_for_timeout(570)
 z=record('lineReturn')
 r['text']=z['kept']
 r['selection']=z['kept'] and a['word']==z.get('word') and a['a']==z.get('a')
 try:
  t=field(p,n,'note')
  t.focus()
  p.wait_for_timeout(330)
  h=record('lineFocus')
  r['refocus']=h['kept'] and a['word']==h.get('word') and a['a']==h.get('a')
 except Exception as e:r['focusIssue']=str(e)[:70]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in cfg:
  f=out/(n+'.html');dest=f.with_suffix('.place')
  if dest.exists() or (len(sys.argv)>1 and n not in sys.argv[1:]):continue
  with application(b,f,1280) as (tab,errors):
   r=dict(source=matches(f)['output'],errors=errors)
   try:trial(tab,n,r)
   except Exception as e:r['issue']=str(e)[:160]
   dest.write_text(json.dumps(r))
   print(n,r.get('text'),r.get('selection'),r.get('refocus'),r.get('unavailable'),r.get('issue'),flush=True)
 b.close()
