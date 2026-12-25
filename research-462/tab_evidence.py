from check import *
def options():
 return '<optgroup label="Keyboard · Tab to door"><option value="tab.next">Right arrow</option><option value="tab.back">Left arrow</option></optgroup>'
def assess(f):
 path=root/'tab_order'/(f.stem+'.json')
 r=read(path)
 assert r['source']==matches(f)['output'] and not r['errors']
 keys=[k for k in r if k.isnumeric()]
 if not keys:return None,None,None
 k=keys[-1];d=r[k]
 assert r['stops'][int(k)]==d['item']
 return path,k,d
def pair(f,broken):
 path,i,d=assess(f)
 out={}
 for k in ('next','back'):
  title='tab.'+k
  if not d:out[title]=None,'Door control not identified in tab sequence';continue
  img=path.with_suffix('.'+i+'.'+k+'.jpg')
  assert d[k+'Image']==sha(img.read_bytes())
  out[title]=img,f'Tab stop {int(i)+1} | Left door · {d["start"][0]:g}° → {d[k][0]:g}° | Right door · {d[k][1]:g}°'
 return out
