from common import *
for f in sorted(out.glob('*.html')):
 if not f.with_suffix('.json').exists():continue
 meta=matches(f)
 s=get(f)
 print(f.stem,meta['valid'],len(s),meta['traces'],len(meta['hint']))
 print(re.findall(r'<iframe[^>]*>',s,re.I)[:4])
 print('dialogs',re.findall(r'\b(?:confirm|prompt|alert)\(',s))
 try:extra.wrap(s);print('ready')
 except AssertionError:print('inspect first')
