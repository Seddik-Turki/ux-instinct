from pathlib import Path
prev=Path('../research-447')
s=(prev/'comparison.py').read_text(encoding='utf8')
s="""from measure import *
import render442,base64,shutil
name='.'
methods={str(w):str(w)+' px' for w in widths}
labels=dict(start='Start',orbit='Orbit',zoom='Zoom in')
def sequence(m):return list(labels)
def pair(case):
 data={}
 r=read(base/(case+'.results.json'))
 for m in methods:
  for k in labels:
   key=m+'.'+k
   row=r[key]
   pic=base/(case+'.'+key+'.jpg')
   assert sha(pic.read_bytes())==row['image']
   data[key]=(pic,m+" px · "+labels[k]+" · Check both angle labels and the heading.")
 return data
"""+s[s.index('def build():'):]
s=s[:s.index("task='")]+"task='Choose Phone or Replay tests at 390 px. Check whether you can read the whole heading and both angles before and after orbiting. Try dragging a label.')"+s[s.index('\n for k in cases:'):]
s=s.replace('447','452').replace('icons452','labels452').replace('History and chat','Angle labels').replace('The same app appears on both sides with a single change to icon identifiers.','Both sides use the same underlying model. This comparison focuses on the viewer.')
Path('comparison.py').write_text(s,encoding='utf8')
s=(prev/'verify.py').read_text(encoding='utf8').replace('/447/','/452/')
s=s[:s.index("   z.click('[data-tab=chat]")] + """   t=z.locator('.panel-tag').first
   a=t.locator('b').inner_text()
   bb=t.bounding_box()
   gesture(p,[bb['x']+0.5*bb['width'],bb['y']+0.5*bb['height'],0,-16])
   p.wait_for_timeout(530)
   after=t.locator('b').inner_text()
   assert a!=after,(case,width,a,after)
   p.evaluate('document.exitFullscreen()');p.wait_for_timeout(550)
   assert t.locator('b').inner_text()==after
""" + s[s.index('   with p.context.expect_page()'):]
Path('verify.py').write_text(s,encoding='utf8')
