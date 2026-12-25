from pathlib import Path
import sys,tempfile
with tempfile.TemporaryDirectory() as td:
 page=str(Path(td)/'sample.html')
 src=Path('compare.py').read_text(encoding='utf8').replace('for i in [1,2]:','for i in [1]:').replace('for model in models:', 'for model in models[:1]:').replace("for arm in ['control','nudge']:","for arm in ['control','control']:").replace("lab/'Review.html'","Path("+repr(page)+")")
 exec(src)
 sys.argv.append('--sample')
 src=Path('steps_test.py').read_text(encoding='utf8').replace("Path('sample.html')","Path("+repr(page)+")").replace("'-nudge' if j==side else '-control'","'-control'")
 exec(src)
