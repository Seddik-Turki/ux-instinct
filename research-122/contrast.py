from exercise import *
def luminance(css):
 rgb=[int(x)/255 for x in re.findall(r'\d+',css)[:3]]
 return sum(w*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for w,v in zip([.2126,.7152,.0722],rgb))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 name='show2-sol-control'
 f=out/(name+'.html')
 result={}
 for w in [390,600,1280]:
  with application(b,f,w) as (tab,errors):
   p=tab()
   btn=getloc(p,'edit',name)
   d=btn.evaluate("""e=>{let s=getComputedStyle(e);return {ink:s.color,paper:s.backgroundColor,opacity:s.opacity,image:s.backgroundImage,font:s.fontSize}}""")
   if d['image']=='none' and d['opacity']=='1' and d['paper'].startswith('rgb('):
    a,bg=sorted(map(luminance,[d['ink'],d['paper']]))
    d['ratio']=round((bg+.05)/(a+.05),3)
   result[w]=d
 print(result)
 Path('contrast.json').write_text(json.dumps(result))
 b.close()
