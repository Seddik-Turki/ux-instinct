# Allow exactly only reviewed empty editor containers, retaining the other gallery checks.
import extra,buildreview
old=extra.wrap
def checked(s):
 import pathlib,json
 allowed=json.loads(pathlib.Path(__file__).with_name("allowed.json").read_text(encoding="utf8"))
 allowed += [s.replace('\n','\r\n') for s in allowed if '\n' in s]
 for i,tag in enumerate(allowed):
  assert s.count(tag)<=1 and f'__EMPTY_FIELD_{i}__' not in s
  s=s.replace(tag,f'__EMPTY_FIELD_{i}__')
 result=old(s)
 for i,tag in enumerate(allowed):result=result.replace(f"__EMPTY_FIELD_{i}__",tag)
 return result
extra.wrap=buildreview.wrap=checked
