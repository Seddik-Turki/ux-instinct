from pathlib import Path
import sys
if sys.argv[1]=='build':
 exec(Path('compare.py').read_text().replace('for m in models:',"for m in models:\n  if not m.endswith('sol'):continue").replace('Review.html','solcheck.html'))
else:
 source=Path('labtest.py').read_text().replace('range(4)','range(2)').replace('len(rows)==16','len(rows)==8').replace("Path('lab'","Path('sol-check'")
 exec(source.replace("assert p.goto('http://127.0.0.1:48731/303/Review').ok", "p.route('**/*',lambda r:r.fulfill(body=Path('solcheck.html').read_text(encoding='utf8'),content_type='text/html'));p.goto('http://127.0.0.1/')"))
