from pathlib import Path
import sys
lab=Path(__file__).resolve().parent
kind=sys.argv.pop(1)
assert kind in ('direct','intentional')
n=218 if kind=='direct' else 219
sys.path.insert(0,str(lab.parent/f'research-{n}'))
src=lab.parent/f'research-{227 if n==218 else 226}/{kind}.py'
s=src.read_text()
if n==218:s=s.replace("'urn'","'rover'").replace('vase','capsule')
s=s.replace('dst=f.with_suffix','dst=(lab/f.name).with_suffix').replace('screenshot(path=f.with_suffix','screenshot(path=(lab/f.name).with_suffix')
if n==218:
 import common,inspect,extra
 source=inspect.getsource(common.application).replace('p.goto(url)','p.goto(url,timeout=16000)')
 exec(source,vars(extra))
 common.application=extra.application
exec(compile(s,str(src),'exec'))
