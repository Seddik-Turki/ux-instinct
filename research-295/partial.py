from pathlib import Path
import sys
code=Path('compare.py').read_text().replace('for m in models:',"for m in ['gpt-6.2-sol']:").replace("Path('Review.html')","Path('partial.tmp')")
exec(code)
test=Path('live.py').read_text()
a=next(line for line in test.splitlines() if 'assert p.goto' in line)
test=test.replace(a,"  p.route('**/*',lambda r:r.fulfill(body=Path('partial.tmp').read_text(encoding='utf8'),content_type='text/html'));p.goto('http://127.0.0.1/')").replace('range(4)','range(2)').replace('live.json','partial.json')
exec(test)
