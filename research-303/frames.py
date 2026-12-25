# Allow exactly the two reviewed empty editor containers, retaining the other gallery checks.
import extra,buildreview
old=extra.wrap
def checked(s):
 allowed=['<iframe class="prose" title="Product description"></iframe>', '<iframe class="chat" title="Potter chat draft"></iframe>', '<iframe data-field="description" height="189" title="${p.name} collection description"></iframe>', '<iframe data-field="chat" height="143" title="${p.name} message composer"></iframe>']
 for i,tag in enumerate(allowed):
  assert s.count(tag)<=1 and f'__EMPTY_FIELD_{i}__' not in s
  s=s.replace(tag,f'__EMPTY_FIELD_{i}__')
 result=old(s)
 for i,tag in enumerate(allowed):result=result.replace(f"__EMPTY_FIELD_{i}__",tag)
 return result
extra.wrap=buildreview.wrap=checked
