from common import *
pattern=re.compile(r'\b(?:fetch|XMLHttpRequest|WebSocket|window\.open|importScripts|eval)\s*\(|\blocation(?:\.href)?\s*=|<iframe|<object|<embed|<script[^>]+src',re.I)
for f in sorted(out.glob('*.html')):
 if not f.with_suffix('.json').exists():continue
 raw=get(f)
 try:extra.wrap(raw);continue
 except AssertionError:pass
 for m in pattern.finditer(raw):
  print(f.stem,raw[max(0,m.start()-25):m.end()+110].replace('\n',' '))
