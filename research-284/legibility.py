from test import *
exec(Path("labels.py").read_text().split('def run(tab')[0])
scan=r"""()=>{
 const out={crop:[],ellipsis:[],occluded:[],mixed:[],runs:0},c=document.querySelector("canvas"),b=c?.getBoundingClientRect(),labels=window.currentLabels?.()||{count:0};
 const walk=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT)
 for(let t;t=walk.nextNode();){
 const el=t.parentElement,name=t.textContent.trim().slice(0,45)
 if(!name||el.closest('script,style,canvas,textarea,select,svg')||!el.checkVisibility({opacityProperty:true,visibilityProperty:true}))continue
 const range=new Range();range.selectNodeContents(t)
 for(const r of range.getClientRects()){
 if(r.width<5||r.height<6||r.right<=0||r.bottom<=0||r.left>=innerWidth||r.top>=innerHeight)continue
 let fail=false
 for(let a=el;a&&a!==document.body;a=a.parentElement){
 const css=getComputedStyle(a),p=a.getBoundingClientRect()
 if(/hidden|clip/.test(css.overflowX)&&(p.right+3<r.right||p.left-3>r.left)){
 out[css.textOverflow==='ellipsis'?'ellipsis':'crop'].push([name,Math.ceil(Math.max(r.right-p.right,p.left-r.left))]);fail=true;break
 }
 if(/scroll|auto/.test(css.overflowX)&& (p.left>r.right||p.right<r.left)){fail=true;break}
 }
 if(fail)continue
 out.runs++
 const x=r.left+r.width/2,y=r.top+r.height/2
 if(x>0&&x<innerWidth&&y>0&&y<innerHeight&&getComputedStyle(el).pointerEvents!=='none'){
 let a=document.elementFromPoint(x,y)
 if(a&&!a.contains(el)&&!el.contains(a))out.occluded.push([name,a.tagName,String(a.className).slice(0,28)])
 }
 for(let q of labels.glyphs||[]){
 const [x1,y1,x2,y2]=q.rect
 if(Math.min(b.left+x2*b.width/c.width,r.right)-Math.max(b.left+x1*b.width/c.width,r.left)>5&&Math.min(b.top+y2*b.height/c.height,r.bottom)-Math.max(b.top+y1*b.height/c.height,r.top)>4)out.mixed.push([name,q.text])
 }
 }
 }
 out.canvas=labels.count;return out
}"""
probe=probe.replace('return {count:recent.length','return {glyphs:recent,count:recent.length')
exec(Path('layout.py').read_text().split('with sync_playwright()')[0])
def audit(p,w):
 p.set_viewport_size(dict(width=w,height=860))
 p.wait_for_timeout(540)
 result=p.evaluate(scan)
 result.update(p.evaluate(check))
 result.update(p.evaluate('currentLabels()'))
 return result
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for f in sorted(out.glob('show*.html')):
   dest=f.with_suffix('.fit')
   if dest.exists() or not f.with_suffix('.1280').exists():continue
   with application(b,f,1280) as (tab,errors):
    p=tab()
    p.add_init_script(probe)
    p.reload(timeout=20000)
    p.wait_for_timeout(980)
    result={}
    for w in [1280,1040,900,768,600,390,320]:
     d=audit(p,w)
     result[w]=d
     if any(d[k] for k in ('crop','occluded','mixed','ellipsis','pairs','clipped','hits','overflow')):p.screenshot(path=f.with_suffix('.fit'+str(w)+'.jpg'),quality=90)
    dest.write_text(json.dumps(dict(source=matches(f)['output'],errors=errors,widths=result)))
    print(f.stem,{k:sum(bool(v[k]) for v in result.values()) for k in ('crop','occluded','mixed','ellipsis')},flush=True)
  b.close()
