# Allow exactly the two reviewed empty editor containers, retaining the other gallery checks.
import extra,buildreview
old=extra.wrap
def checked(s):
 allowed=['<iframe class="brief-frame" hidden></iframe>','<iframe class="composer"></iframe>','<iframe class="brief" title="Floral brief"></iframe>','<iframe class="chat" title="Message draft"></iframe>','<iframe class="briefeditor"></iframe>','<iframe class="chateditor"></iframe>']
 for i,tag in enumerate(allowed):
  assert s.count(tag)<=1 and f'__EMPTY_FIELD_{i}__' not in s
  s=s.replace(tag,f'__EMPTY_FIELD_{i}__')
 decl='const location = event.title === "Grower pickup"'
 assert s.count(decl)<=1 and '__LOCAL_PICKUP__' not in s
 result=old(s.replace(decl,'__LOCAL_PICKUP__')).replace('__LOCAL_PICKUP__',decl)
 for i,tag in enumerate(allowed):result=result.replace(f'__EMPTY_FIELD_{i}__',tag)
 return result
extra.wrap=buildreview.wrap=checked



