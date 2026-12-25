from study import *
cfg=read(root/'selectors.json')
for p in sorted(out.glob('*.dom')):
 if p.stem in cfg:continue
 info=read(p)['1280']
 print(p.stem,info['errors'])
 for item in [x for x in info['controls'] if not str(x[4]).strip().isdigit()][:24]:print('|'.join(str(x or '')[:38].replace('\n',' ') for x in item))
 s=get(p.with_suffix('.html'))
 for tag in re.findall(r'<(?:div|ul|section|ol|table|main|article)\s+[^<>]{1,170}>',s,re.I):
  if re.search(r'batch|soil|cost|plant|price|total|cost|quote|paper|note|message|quantit|messages|thread|chat-log|role=.log.|transcript|yield|portion|serving|method|instructions',tag,re.I):print(tag[:95])



