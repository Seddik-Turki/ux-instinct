from pathlib import Path
p=Path('host.py')
p.write_text(p.read_text().replace('research-487/UX-Instinct-v2.18.27','research-489/UX-Instinct-v2.18.28').replace('c18c5867391cb53d6ee5bacb6b1f2d30cb1c3a543d9b304b77b1eafe6144167b','428fff2216b864a882ea56a9119f1e107f3c877a56a2ec1f005eb7bf35ef9f99'))
p=Path('study.py')
s=p.read_text()
helper="""def expand(hint):
 with zipfile.ZipFile(archive) as z:
  parts=z.read('ux-instinct/references/commands.md').decode().split('\\n\\n')
 picked=[]
 for cue,start in [('BOTH texts','Open two tabs before typing.'),('Arrow keys','For independent parts,'),('unchanged since press','If drafts can sync'),('unchanged since press','Test an idle tab visit'),('unchanged since press','After a replacement,')]:
  if cue in hint:
   v,=[a.strip() for a in parts if a.strip().startswith(start)]
   picked.append(v)
 assert len(picked)==5
 return '\\n\\n'.join([hint]+picked)
"""
assert 'def expand' not in s
p.write_text(s.replace('def sign():',helper+'def sign():').replace('   assert hint==','   if arm=="nudge":hint=expand(hint)\n   assert hint=='))
p=Path('inspect_builds.py')
s=p.read_text()
p.write_text(s[:s.index('assert len(old)')]+"assert len(old)<=1450 and new==expand(old) and 'unchanged since press' in old\nprior=archive\n"+s[s.index('for folder,archive_path'):])
from study import *
for folder in ['prior','fix']:
 with zipfile.ZipFile(archive) as z:
  for k in ['route.py','library.json']:Path(folder,k).write_bytes(z.read('package/'+k))
event=subprocess.check_output([sys.executable,'fix/route.py','hook-inline'],input=json.dumps(dict(prompt=prompt('show1'))),encoding='utf8')
hint=json.loads(event)['hookSpecificOutput']['additionalContext']
for name,v in [('prior',hint),('revised',expand(hint))]:
 Path(name+'.txt').write_text(v,encoding='utf8')
 print(name,len(v))

