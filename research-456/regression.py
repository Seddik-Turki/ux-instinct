from compare import *
sys.path.insert(0,str(base.parent/'research-455'))
import test_send as send
send.out=base/'fresh'
send.folder=base/'different'
send.folder.mkdir(exist_ok=True)
with browser() as b:
 for i in (1,2):
  send.run_trial(b,stem,i)
  r=read(send.folder/f'{stem}.{i}.json')
  ref=read(base.parent/'research-455'/'records'/f'{stem}.{i}.json')
  assert r['source']==matches(prepare('fresh'))['output']
  for k in send.steps:
   for field in ['text','copies']:
    assert r[k][field]==ref[k][field], (k,field)
  print(i,'agrees with original at all eight stops')
