from pathlib import Path
def patch(name,items):
 p=Path(name+'.py')
 s=p.read_text(encoding='utf8')
 for a,b in items:
  assert s.count(a)==1,a
  s=s.replace(a,b)
 p.write_text(s,encoding='utf8')
patch('gallery_build',[('def smokePath(f):',"""from arrows import strokes
allm['arrows']=strokes
sections.append(('Arrow keys',['Chat draft','Click left cover','Right arrow','Hold for four events','Undo held key','Undo tap','Redo tap']))
def smokePath(f):"""),('elif m in groups:',"elif m in groups or m=='arrows':")])
patch('audit',[(' path=smokePath(f)',""" path=dest/(n+'.arrows.json')
 if path.exists():
  z=read(path);assert not z['errors'] and z['source']==meta['output']
  a,b,c,d,e,f1,g=[z[k]['angles'] for k in strokes]
  r['keyNudge']=same(a,b) and abs(b[0]-c[0])>.01 and abs(b[1]-c[1])<.01
  r['keyGroup']=r['keyNudge'] and not same(d,c) and same(e,c) and same(f1,a) and same(g,c)
  r['keyText']=all(z[k]['values']==z['start']['values'] for k in strokes)
 path=smokePath(f)"""),("[*modes,*groups,'restart']","[*modes,*groups,'restart','arrows']")])
Path('identify.py').write_text("""import compare
from common import *
def identify(p):
 s=p.locator('#panels iframe:visible').first.get_attribute('srcdoc')
 matches=[f for f in out.glob('*.html') if compare.app(f).replace('__SAVED__','[]')==s]
 assert len(matches)==1,len(matches)
 return matches[0]
""")
for name in ['live_tab','steps']:
 p=Path(name+'.py')
 s=p.read_text()
 s='from identify import identify\n'+'\n'.join(l for l in s.splitlines() if 'sides[index]' not in l and 'records[index].id' not in l and 'idx=int(j==' not in l and 'f=out/(name+' not in l)
 key="p.click('#solo'+label)"
 p.write_text(s.replace(key,key+(";n=identify(p).stem" if name=='live_tab' else ";f=identify(p)")))

