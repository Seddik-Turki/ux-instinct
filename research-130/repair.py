from study import *
f=root.parent/'research-128/outputs/show1-sol-nudge.html'
source=f.read_bytes()
meta=read(f.with_suffix('.json'))
assert sha(source)==meta['output']
broken=b'Boolean(read(deliveredKey(message.job, message.rev));'
assert source.count(broken)==1
fixed=source.replace(broken,broken[:-1]+b');')
assert len(fixed)==len(source)+1
meta.update(original=meta['output'],output=sha(fixed),diagnostic='One closing parenthesis inserted in delivered. No regeneration.')
(out/f.name).write_bytes(fixed)
(out/f.with_suffix('.json').name).write_text(json.dumps(meta))
Path('change.json').write_text(json.dumps({k:meta[k] for k in ['original','output','diagnostic']},indent=2))
