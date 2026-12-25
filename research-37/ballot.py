from pathlib import Path
old=Path('../research-36')
for f in ['verify.py','audit.py','compare.py','review.py','review.template.html','drift.py','bundle.py','density.py']:
 s=(old/f).read_text(encoding='utf8').replace('research-34','research-36').replace('v2.12.1.zip','v2.12.2.zip').replace('Round-36','Round-37').replace('Round 36','Round 37').replace('round36','round37').replace('instinct-36','instinct-37')
 s=s.replace('2.12.1 on','2.12.2 on').replace('2.12 with 2.12.1','2.12.1 with 2.12.2').replace('version2121','version2122')
 if f in ('compare.py','density.py'):s=s.replace('2.12.1','newversion').replace('2.12','2.12.1').replace('newversion','2.12.2')
 if f=='bundle.py':s=s.replace('density.py precision','hidpi.py density.py precision')
 Path(f).write_text(s,encoding='utf8')
s=(old/'isolate.py').read_text(encoding='utf8')
s=s.replace("def check(tab,w):","def check(tab,w):").replace("  hits=[]","  hits=[]\n  ratio=c.evaluate('e=>[e.width/e.getBoundingClientRect().width,e.height/e.getBoundingClientRect().height]')").replace("b['x']+x+.5,b['y']+y+.5","b['x']+(x+.5)/ratio[0],b['y']+(y+.5)/ratio[1]").replace("dict(pixels=pts","dict(ratio=ratio,pixels=pts")
s=s[:s.index("if __name__")]+"""
class DoubleDensity:
 def __init__(self,b):self.b=b
 def new_context(self,**kwargs):return self.b.new_context(device_scale_factor=2,**kwargs)
if __name__=='__main__':
 results={}
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for ver,d in [('2.12.1',root.parent/'research-36'),('2.12.2',root)]:
   results[ver]={}
   for w in [390,1280]:
    with application(DoubleDensity(b),d/'pilot/escapement-sol-skill.html',w) as (tab,errors):
     data=results[ver][w]=check(tab,w)
     print(ver,w,[(k,round(r['ratio'][0],2),r['correct'],len(r['pixels']))for k,r in data.items()],errors,flush=True)
     assert not errors
  b.close()
 (root/'hidpi.json').write_text(json.dumps(results,indent=2))
"""
Path('hidpi.py').write_text(s,encoding='utf8')
