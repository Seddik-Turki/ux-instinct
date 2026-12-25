import sys,io,html
from pathlib import Path
sys.path.insert(0,str(Path('../research-518').resolve()))
from jobs import *
from PIL import Image
from playwright.sync_api import sync_playwright
from collections import Counter

script=Path(__file__).with_name('sample.js').read_text()
def lum(c):
 def linear(v):
  s=v/255
  return s/12.92 if s<=.04045 else ((s+.055)/1.055)**2.4
 return sum(linear(v)*k for v,k in zip(c,[.2126,.7152,.0722]))
def ratio(a,b):
 lo,hi=sorted([lum(a),lum(b)])
 return (hi+.05)/(lo+.05)
def probe(p,fr):
 rows=fr.evaluate(script)
 def image():return Image.open(io.BytesIO(p.screenshot())).convert('RGB')
 before=image()
 tag=fr.add_style_tag(content='*{transition:none!important;-webkit-text-fill-color:transparent!important}')
 fr.evaluate("()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true))))")
 p.wait_for_timeout(200)
 bg=image()
 tag.evaluate('e=>e.remove()')
 for row in rows:
  r=row['rect']
  pixels=[y for x,y in zip(before.crop(r).getdata(),bg.crop(r).getdata()) if max(abs(a-b) for a,b in zip(x,y))>15]
  if len(pixels)<12:continue
  color,count=Counter(pixels).most_common(1)[0]
  if count<.97*len(pixels):continue
  row.update(bg=color,ratio=ratio(row['color'],color))
 return rows,before
def measure(p,f):
 rows,_=probe(p,f)
 selected={}
 for x in rows:
  i=x['i']
  if i not in selected or x.get('ratio',100)<selected[i].get('ratio',100):selected[i]=x
 measured=[x for x in selected.values() if 'ratio' in x]
 flags=[x for x in measured if x['ratio']<(3 if x['large'] else 4.5)]
 return dict(candidates=len(selected),scored=len(measured),low=len(flags) if measured else None,actions=sum(x['action'] for x in flags) if measured else None,rows=list(selected.values()))

