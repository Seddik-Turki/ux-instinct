from scan import *
overlap="""j=>{
const r=j.getBoundingClientRect(),root=document.querySelector('.feed')||document.querySelector('.thread')||document.querySelector('.messages')
const box=root.getBoundingClientRect()
let walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),n,count=0
while(n=walker.nextNode()){
 if(!n.data.trim()||j.contains(n)||getComputedStyle(n.parentElement).visibility!='visible')continue
 const range=document.createRange();range.selectNodeContents(n)
 for(const t of range.getClientRects()){
  let a=Math.max(r.left,t.left,box.left),b=Math.min(r.right,t.right,box.right),c=Math.max(t.top,r.top,box.top),d=Math.min(t.bottom,r.bottom,box.bottom)
  if(b-a>6&&d-c>5&&j.contains(document.elementFromPoint((a+b)/2,(c+d)/2)))count++
 }
}
return count
}"""
def run2(b,i,f):
 with start(b,f) as (tab,errors):
  p=tab();p.set_default_timeout(4300)
  p.set_viewport_size({'width':390,'height':560});p.wait_for_timeout(950)
  if i==2:p.add_style_tag(content=".jumpbottom{position:static;flex:none;align-self:center;margin:1px auto;padding-block:4px}")
  d={'source':sha(f.read_bytes()),'errors':errors,'rows':[]}
  t=p.locator(['.messages','.thread','.feed','.thread','.thread','.thread','.thread','.thread'][i]).first
  j=p.locator('#jump,#jumpbottom,.jump').first
  shots=0
  for step in range(9):
   t.evaluate('(e,i)=>e.scrollTo({top:(e.scrollHeight-e.clientHeight)*i/10,behavior:"instant"})',step)
   p.wait_for_timeout(380)
   g=p.evaluate(js);show=j.is_visible()
   o=j.evaluate(overlap) if show else 0
   d['rows'].append([g['top'],g['range'],show,o,len(g['rows']),sum(not x[3] for x in g['rows'])])
   if o and not shots:p.screenshot(path=f'{i}-overlap.jpg');shots+=1
   if step==4:p.screenshot(path=f'{i}-middle.jpg',quality=92)
  t.evaluate('e=>e.scrollTo({top:e.scrollHeight*.15,behavior:"instant"})');p.wait_for_timeout(360)
  if j.is_visible():
   p.mouse.click(*center(j));p.wait_for_timeout(1200)
   d['gap']=t.evaluate('e=>e.scrollHeight-e.scrollTop-e.clientHeight')
  Path(f'{i}-retry.json').write_text(json.dumps(d));print(i,g['range'],d.get('gap'),shots,flush=True)
with browser() as b:
 for i,f in enumerate(files):
  if i not in (2,3,7):continue
  try:run2(b,i,f)
  except Exception as e:print(i,type(e).__name__,str(e)[:95],flush=True)

