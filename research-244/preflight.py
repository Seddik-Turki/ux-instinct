from pathlib import Path
import sys
lab=Path.cwd()
target=lab/'early'
target.mkdir(exist_ok=True)
sys.path.insert(0,str(lab))
s=Path('compare.py').read_text().replace("for k in tasks:","for k in ['show1']:").replace("Path(page+'.html')","(target/'sample.html')")
exec(s)
for script in sys.argv[1:]:
 text=(lab/(script+'.py')).read_text()
 text=text.replace('range(4):','range(2):').replace("assert p.goto('http://127.0.0.1:48731/244/Review').ok", """p.route('**/*',lambda rt:rt.fulfill(body=(target/'sample.html').read_text(encoding='utf8'),content_type='text/html') if rt.request.url.endswith('/fixture') else rt.abort())
  assert p.goto('http://127.0.0.1:48731/fixture').ok""")
 text=text.replace("Path(f'live{w}.json')","(target/f'live{w}.json')").replace("Path('images.json')","(target/'images.json')")
 exec(text)
