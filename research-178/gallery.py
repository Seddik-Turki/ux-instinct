from pathlib import Path
def load(f):return (Path('../research-177')/f).read_text(encoding='utf8').replace('177','178').replace("['Review']","['Review','Revision']").replace("2.17.35","2.17.18")
def save(f,s):Path(f).write_text(s,encoding='utf8')
save('samples.py',"from pathlib import Path\nimport sys\nsys.path.insert(0,str(Path('../research-117').resolve()))\n"+load('samples.py').replace("f.with_suffix('.'+mode)","Path(f.stem+'.'+mode+'.json')"))
save('check_sequence.py',load('check_sequence.py').replace('==256','==512'))
save('ballot_test.py',load('ballot_test.py'))
for f in ['replay.html','replay.js','compare.py']:
 s=load(f).replace('Limelight · Stage planner','Bayline · Selection').replace('piano','kiln').replace('Piano','Kiln').replace('Sofa','Bench').replace('sofa','workbench').replace('Lamp','Shelves').replace('lamp','shelving')
 if f=='compare.py':s+="\nbuild('Revision','prior','nudge')\n"
 save(f,s)
