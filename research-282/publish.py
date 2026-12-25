from pathlib import Path
import subprocess,sys
def run(s):subprocess.run([sys.executable,s],check=True)
run('prepare.py')
run('compare.py')
initial=Path('Review.html').read_bytes()
run('extend.py')
template=Path('template.py')
template.write_text(template.read_text().replace('282-Review-v1','282-Reopen-v1').replace("'Review.html'","'Reopen.html'").replace('Interrupted keyboard edits','Keyboard recovery'))
for f in ['verify.py','live.py','visual_test.py','ballot_test.py']:
 p=Path(f)
 p.write_text(p.read_text().replace('282/Review','282/Reopen').replace("['Review']","['Reopen']"))
run('compare.py')
assert initial==Path('Review.html').read_bytes()
