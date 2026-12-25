from pathlib import Path
base=Path('../research-508')
p=(base/'pack.py').read_text()
p=p[:p.index(' pos=')]+""" old='Compare the same phone view before and after typing several lines. Keep messages readable and the main action prominent. Reuse controls for shortcuts.'
 assert s.count(old)==1
 s=s.replace(old,'Compare the same phone view after typing several lines and reducing height. Keep messages, caret and Send visible. Reuse controls for shortcuts.')
 pos=s.index('\\n return cue',s.index('Compare the same phone view'))
 s=s[:pos]+Path('hint.txt').read_text().rstrip()+s[pos:]
 data[k]=s.encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.31 candidate',b'2.18.32 candidate')
k='ux-instinct/references/visual-review.md'
data[k]=data[k].replace(b'# Visual review evidence',b'# Visual review evidence\\n\\n'+Path('checks.md').read_bytes())
data['test_sight.py']=Path('test_sight.py').read_bytes()
"""+p[p.index('for preview in'):]
p=p.replace('research-503','research-508').replace('2.18.32','2.18.33').replace('2.18.31','2.18.32').replace('5b7d69f2c1692a5d45bd5b19c468590bd72cc62f4df36cfe09c7540f3babed05','83a5383eb8bb83bf1d58f25a3be9356c3f2989e0bf664588b4ef3e3e801fbcc9')
Path('pack.py').write_text(p)

