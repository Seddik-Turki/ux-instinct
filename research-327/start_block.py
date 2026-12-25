from study import *
import time
previous=root.parent/'research-325'
assert get(previous/'brief.txt')==get(root/'brief.txt')
assert read(root/'freeze.json')['prompts']==read(previous/'freeze.json')['prompts']
assert read(root/'freeze.json')['plan']==read(previous/'freeze.json')['plan']
assert 'Also on remote Send.' in get(root/'revised.txt') and 'Also on remote Send.' not in get(previous/'revised.txt')
k,m=sys.argv[1:]
assert m in ['astra','sol'] and k in tasks
model=next(x for x in models if x.endswith(m))
sources=[previous/'outputs'/(k+'-'+m+'-'+arm+'.json') for arm in ['control','nudge']]
until=time.monotonic()+1800
while not all(p.exists() for p in sources):
 if time.monotonic()>until:raise TimeoutError(k,m)
 time.sleep(12)
for f in sources:
 d=read(f)
 assert d['model']==model and d['valid'] and sha(f.with_suffix('.html').read_bytes())==d['output'] and d['prompt']==sha(prompt(k).encode())
print('Verified original block',k,m,flush=True)
generate(k,model,'nudge')
print(read(out/(k+'-'+m+'-nudge.json'))['valid'],flush=True)
