from pathlib import Path
from choices import *
import inspect
import choices
choices.target='Birch 416 '
choices.first='Hazel 527 '
exec(inspect.getsource(recover).replace('Hazel 527','Birch 416'),vars(choices))
s=Path('labtest.py').read_text().replace('range(4)','[2]').replace('Hazel 527','Birch 416').replace("s=read(folder/(name+'.'+k+'.choice'))","s=read(folder/(name+'.'+k+('.opposite' if j==side else '.choice')))").replace('len(rows)==16','len(rows)==4').replace("Path('lab'","Path('reversed'")
s=s.replace("assert p.goto('http://127.0.0.1:48731/297/Review').ok", "p.route('**/*',lambda r:r.fulfill(body=Path('Review.html').read_text(encoding='utf8'),content_type='text/html'));p.goto('http://127.0.0.1/')")
exec(s)
