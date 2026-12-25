import extra,buildreview
old=extra.wrap
def checked(s):
 allowed=['<iframe title="${project.title} episode notes"></iframe>','<iframe title="${project.title} private chat composer"></iframe>']
 for i,tag in enumerate(allowed):
  assert s.count(tag)<=1 and f'__EMPTY_FIELD_{i}__' not in s
  s=s.replace(tag,f'__EMPTY_FIELD_{i}__')
 result=old(s)
 for i,tag in enumerate(allowed):result=result.replace(f'__EMPTY_FIELD_{i}__',tag)
 return result
extra.wrap=buildreview.wrap=checked
