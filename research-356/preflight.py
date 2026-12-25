from pathlib import Path
import sys,tempfile
with tempfile.TemporaryDirectory() as td:
 page=str(Path(td)/'sample.html')
 j=1 if Path.cwd().name=='research-355' else 2
 src=Path('compare.py').read_text(encoding='utf8').replace('for i in [1,2]:',f'for i in [{j}]:').replace('for model in models:', 'for model in models[1:]:').replace("lab/'Review.html'","Path("+repr(page)+")")
 exec(src)
 sys.argv.append('--sample')
 src=Path('steps_test.py').read_text(encoding='utf8').replace("Path('sample.html')","Path("+repr(page)+")")
 exec(src)
