from pathlib import Path
import hashlib,shutil,zipfile
assert not Path('freeze.json').exists()
old=Path('../research-524')
ui=Path('../research-525')
v=Path('../research-529')
archive='UX-Instinct-v2.18.40-candidate.zip'
shutil.copyfile(v/archive,archive)
newhash=hashlib.sha256(Path(archive).read_bytes()).hexdigest()
assert newhash=='57eb77b9a986d2270522b7a12fb8dacdc8af059828e2822f9f636ebb428bce62'
with zipfile.ZipFile(archive) as z:
 for f in ['package/route.py','package/library.json','ux-instinct/scripts/visual-probe.js']:z.extract(f,'release')
for k in ['wardrobe','screen']:
 shutil.copyfile(old/(k+'.txt'),k+'.txt')
 shutil.copyfile(v/(k+'.txt'),k+'-cue.txt')
for k in ['freeze.py','run.py','host.py','protocol.md','qa.py','prepare.py','ballot.py','task.html','task.js']:
 s=((ui if (ui/k).exists() else old)/k).read_text(encoding='utf8')
 s=s.replace('2.18.37','2.18.40').replace('3ed22417a4012c7648499a367149cae8e068140c950355734d1e6de2393f26b3',newhash)
 if k=='protocol.md':s+='\n'+Path('contrast-plan.md').read_text(encoding='utf8')
 if k=='freeze.py':s=s.replace("frozen=['freeze.py'", "frozen=['sample.js','metrics.py','prepare.py','ballot.py','task.js','task.html','release/ux-instinct/scripts/visual-probe.js','freeze.py'")
 if k=='run.py':s=s.replace('  from host import ask,setup',"""  if any((root.parent/'research-524/outputs').glob('*')):raise ValueError('Original pilot started. Do not duplicate it.')
  from host import ask,setup""")
 if k in ['prepare.py','qa.py','ballot.py']:s=s.replace('525','530')
 if k=='prepare.py':s=s.replace("study=root.parent/'research-524'","study=root").replace('  path.with_suffix',"""  from metrics import measure
  meta['contrast']=measure(p,f)
  path.with_suffix""",1)
 if k=='qa.py':s=s.replace("root/'server.v2'","root.parent/'research-525/server.v2'").replace("root/'server.next'","hub/'server.py'")
 Path(k).write_bytes(s.encode())
shutil.copyfile('../research-528/sample.js','sample.js')
m=Path('../research-528/repeat.py').read_text().split('def pages')[0].replace("out=Path('samples');out.mkdir(exist_ok=True)","").replace("Path('sample.js')","Path(__file__).with_name('sample.js')")
Path('metrics.py').write_bytes((m+Path('measure.txt').read_text()).encode())
