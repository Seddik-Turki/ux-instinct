from pathlib import Path
src=Path('../research-493')
for k in ['ballot.py','verify.py']:
 s=(src/k).read_text(encoding='utf8').replace('493','502')
 Path(k).write_text(s,encoding='utf8')
s=(src/'publish.py').read_text(encoding='utf8')
s="""from layout import *
import render449,base64,shutil
def options():
 return ''.join(f'<optgroup label="{w} px">'+''.join(f'<option value="{w}.{k}">{text}</option>' for k,text in stages.items())+'</optgroup>' for w in widths)
def samples(name):
 data={};f=version(name)
 for w in widths:
  r=read(f.parent/f'{w}.json')
  assert not r['errors'] and r['source']==matches(f)['output']
  assert r['latest']['remaining']<=1 and not r['latest']['visible']
  assert r['back']['top']==0
  for k in stages:
   a=r[k];img=f.parent/f'{w}.{k}.jpg'
   assert a['overflow']<=0 and sha(img.read_bytes())==a['image']
   if name=='guard':assert a['intersection']==0 and a['layout']['total']==0
   if k in ['grow','latest','back']:assert a['draft']=='Proof 4\\nBlue\\nOrange\\nWhite'
   state='visible' if a['visible'] else 'hidden'
   data[f'{w}.{k}']=img,f"{w} px · Button {state} · Conversation height {round(a['view'])} px"
 return data
"""+s[s.index('def build():'):]
s=s.replace('evidence.options()','options()').replace('send493','latest502').replace('Leafpress · Retyped draft','Halftone · Reading messages')
s=s[:s.index("task='")]+"""task='Compare readability and how much of the conversation fits. Scroll through the messages and try Latest messages. Replay tests includes narrower layouts and a longer draft.')
"""+s[s.index(" for name in ['original'"):]
s=s[:s.index(" p.write_text(get(p)")]+""" p.write_text(get(p).replace('497-Review-v1','502-Review-v1').replace('Round 497 · Halftone','Round 502 · Reading messages').replace('round497-','round502-').replace('Skill on ','Prototype on '),encoding='utf8')
if __name__=='__main__':setup();build()
"""
Path('publish.py').write_text(s,encoding='utf8')

