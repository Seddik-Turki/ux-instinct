from pathlib import Path
import sys
sys.argv.append('--sample')
exec(Path('compare.py').read_text())
k=len(rows)
s=Path('verify.py').read_text().replace("'http://127.0.0.1:48731/284/Review'","Path('sample.html').resolve().as_uri()").replace('range(4)','range(k)').replace('count==784','count==196*k').replace('verification.json','partial.json')
exec(s.replace('pairs=4','pairs=k'))
Path('sample.html').replace('partial.preview')
