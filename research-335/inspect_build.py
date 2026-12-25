from common import *
for p in out.glob('*.1280'):
 if p.stem in read(root/'selectors.json'):continue
 d=read(p)
 print(p.stem,d['errors'],d['layout']['overflow'])
 for tag,id,cls,label,value in d['controls'][:23]:
  print(tag,id,cls,(label or value or '').splitlines()[0][:22] if label or value else '')
 f=p.with_suffix('.html')
 print('parent objects',sorted(set(re.findall(r'\bparent\.(\w+)',get(f)))))
 print('editors',re.findall(r'<(?:textarea|select|iframe|button)\b.{0,90}',get(f))[-9:])
