import study,host,inspect
from pathlib import Path
import json
stem=study.out/'cue-sol-packaged'
assert stem.with_suffix('.attempt').exists() and not stem.with_suffix('.html').exists() and not stem.with_suffix('.json').exists()
assert json.loads(json.dumps(study.sign()))==study.read(study.root/'freeze.json')
note=study.root/'transport.json'
with note.open('x') as fp:json.dump(dict(app=stem.name,exit=1,error='subprocess.TimeoutExpired',seconds=380,output=False,retryCeilingSeconds=660),fp)
stem.with_suffix('.attempt').rename(stem.with_suffix('.timeout'))
src=inspect.getsource(host.ask)
assert src.count('timeout=380')==1
scope=vars(host).copy()
exec(src.replace('timeout=380','timeout=660'),scope)
study.ask=scope['ask']
study.generate('cue','gpt-6.1-sol','packaged')
