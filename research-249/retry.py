from inspect_runs import *
for n in sys.argv[1:]:
 for f in Path(n).glob('*.back*'):
  if f.suffix not in ('.back','.back2'):continue
  d=read(f)
  if 'Locator.input_value' in d.get('issue','') and 'content_frame' in d['issue'] and d.get('events') and 'ack' in d and 'resumed' not in d:
   f.rename(f.with_name(f.name+'.initial'))
   print(f)
