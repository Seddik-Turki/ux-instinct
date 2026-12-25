from pathlib import Path
exec(Path('compare.py').read_text(encoding='utf8').replace('for i in (1,2):','for i in (1,):').replace('Review.html','sample.tmp'))
s=Path('visual_test.py').read_text(encoding='utf8').replace('range(1 if sample else 4)','range(2)').replace('  p.goto(url)',"  p.route('**/*',lambda r:r.fulfill(content_type='text/html',body=Path('sample.tmp').read_text(encoding='utf8')));p.goto('http://127.0.0.1/')").replace("     count+=1","     if i==0 and width==390 and w==568 and j!=side:p.screenshot(path='mobile.png')\n     count+=1").replace('visual_check.json','sample_check.json')
exec(s)
