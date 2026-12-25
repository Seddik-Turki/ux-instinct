from pathlib import Path
from shutil import copyfile
from study import *
prev=root.parent/'research-128'
name='show1-sol-control'
for f in (prev/'outputs').glob(name+'.*'):
 if f.suffix!='.attempt':copyfile(f,out/f.name)
cfg=read(root/'selectors.json')
cfg[name]=read(prev/'selectors.json')[name]
(root/'selectors.json').write_text(json.dumps(cfg,indent=2))
for n in ['compare','live','check_sequence','ballot_test']:
 s=get(root/(n+'.py')).replace('/128/','/130/').replace("'128/","'130/").replace('128-','130-').replace('Round 128','Round 130').replace('range(4):\n   p.select_option','range(1):\n   p.select_option').replace("count()==4","count()==1").replace('==384','==96').replace('for i in range(4):','for i in range(1):')
 if n=='compare':
  s=s.replace('for k in tasks:',"for k in ['show1']:").replace('for m in models:',"for m in ['gpt-6.2-sol']:").replace('Inkroom · ','Inkroom diagnostic · ').replace('Rate design first.', 'One build has a one-character syntax repair. This pair is excluded from benchmark scores.').replace("('Review','control')","('Check','control')")
 if n in ('check_sequence','ballot_test'):s=s.replace("['Review']","['Check']")
 (root/('check_'+n+'.py')).write_text(s,encoding='utf8')

