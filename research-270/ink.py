from test import *
exec(Path('labels.py').read_text().split('def run(tab')[0])
probe=probe.replace('text:String(text),frame,rect:', 'text:String(text),frame,v:v.map(p=>[p.x,p.y]),rect:').replace('return {count:recent.length','return {glyphs:recent,count:recent.length')
probe=probe.replace('text:String(text),frame,v:', 'text:String(text),frame,args,method:name,matrix:[m.a,m.b,m.c,m.d,m.e,m.f],x,y,font:this.font,align:this.textAlign,baseline:this.textBaseline,v:')
alpha=r'''pair=>{
 const source=document.querySelector('canvas')
 const masks=pair.map(t=>{
  const c=document.createElement('canvas');c.width=source.width;c.height=source.height;
  const a=c.getContext('2d');a.setTransform(...t.matrix);a.font=t.font;a.textAlign=t.align;a.textBaseline=t.baseline;
  a[t.method](t.text,t.x,t.y,...t.args)
  return a.getImageData(0,0,c.width,c.height).data
 })
 let overlap=0,left=0,right=0
 for(let i=3;i<masks[0].length;i+=4){
  if(masks[0][i]>16)left++
  if(masks[1][i]>16)right++
  if(masks[0][i]>16&&masks[1][i]>16)overlap++
 }
 return {overlap,left,right}
}'''
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in out.glob('*.html'):
  if not f.with_suffix('.labels1280').exists():continue
  for w in [320,390,768,1280]:
   k=read(f.with_suffix('.labels'+str(w)))
   if not any(k.get(x,{}).get('pairs') for x in ['initial','selected','moved']):continue
   with application(b,f,w) as (tab,errors):
    p=tab()
    p.add_init_script(probe)
    p.reload(timeout=18000)
    p.wait_for_timeout(1030)
    for step in ['initial','selected','moved']:
     if step=='selected':p.mouse.click(*k['point'][:2])
     if step=='moved':
      for _ in range(6):p.keyboard.press('ArrowRight')
     p.wait_for_timeout(430)
     d=p.evaluate('currentLabels()')
     assert d['pairs']==k[step]['pairs'],(f,w,step)
     for i,j in d['pairs']:
      a,z=[next(t for t in d['glyphs'] if t['text']==s) for s in (i,j)]
      rows.append(dict(file=f.name,width=w,step=step,**p.evaluate(alpha,[a,z])))
    assert not errors
 b.close()
print(len(rows),sum(r['overlap'] for r in rows),min(r['left'] for r in rows),min(r['right'] for r in rows))
Path('ink.json').write_text(json.dumps(rows,indent=2))
