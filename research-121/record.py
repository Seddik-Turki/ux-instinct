from study import *
s=get(root.parent/'research-119/report.py').split("live=read")[0]
s=s.replace('rows=[]',"""metrics['Tab forward and back']='traverse.both'
rows=[]""").replace("for k,m,a in plan:","for k,m,a in plan+[(k,m,'prior') for k,m,a in plan if a=='control']:")
s=s.replace(" assert meta['model']==m and meta['arm']==a and meta['hint']==('' if a=='control' else get(root/'revised.txt').strip())",""" assert meta['model']==m
 if a=='nudge':assert meta['hint']==get(root/'revised.txt').strip()
 else:
  src=root.parent/'research-119/outputs'/f.name.replace('prior','nudge')
  assert f.read_bytes()==src.read_bytes()
  for ext in ['native','history','send','cross','recover','ime','queued']:
   assert f.with_suffix('.'+ext).read_bytes()==src.with_suffix('.'+ext).read_bytes()""")
s=s.replace("No skill | Revised","No skill | Prior | Revised").replace("---:|---:|","---:|---:|---:|").replace("['control','nudge']","['control','prior','nudge']")
exec(s)
assert len(read(root/'sequence.json'))==320
for page in ('Review','Revision'):
 live=read(root/('live'+page+'.json'))
 assert len(live)==16
 print(page,{k:sum(bool(r.get(k)) for r in live) for k in ['typed','notesFirst','redo','fresh','notes','draft','overflow','issue']})
Path('README.md').write_text("""# Folklore · Separate editing histories

[No skill vs revised](http://127.0.0.1:48731/121/Review) · [Earlier vs revised](http://127.0.0.1:48731/121/Revision)

"""+get(root/'protocol.md')+'\n\n'+'\n'.join(table)+"""

Revised means 2.17.20, prior means 2.17.19. Each column includes two generations from Astra 6.3 and two from Sol 6.2. The new builds received locally routed text inline. Original builds and their previous measurements are unchanged. Tab traversal is an additional fresh test for all 12 builds. Results measure the same task repeatedly and do not establish generalization.

The gallery replay displays the start of each notes field and the entire synthetic chat draft at five checkpoints. It uses the standalone runs. Live frames are separate copies and do not mutate the recorded data. For native browser commands the harness dispatches Edge editing commands through CDP. Keyboard input uses Ctrl+Z and Ctrl+Shift+Z. Both check focus and text in both fields after each step. The interruption, composition and offline cases use the same probes as study 119.

The gallery runs the apps in separate sandboxed frames. The earlier build requiring a nested frame adapter retains that adapter in the live gallery only. The standalone scores always use original outputs. Submissions require the local review hub. Scripts use sibling research folders in the original workspace. No real votes included.

"""+get(root/'notes.md'),encoding='utf8')
with zipfile.ZipFile('Folklore-121.zip','w',8) as z:
 for f in [*root.glob('*.py'),*root.glob('*.js'),*root.glob('*.txt'),*root.glob('*.md'),root/'results.csv',root/'freeze.json',root/'selectors.json',*root.glob('*.html'),*root.glob('*.png'),root/'sequence.json',*root.glob('live*.json'),*out.glob('show*'),archive]:
  if f.parent==out and f.suffix in ['.attempt','.json']:continue
  z.write(f,f.name if f==archive else f.relative_to(root))
assert not zipfile.ZipFile('Folklore-121.zip').testzip()

