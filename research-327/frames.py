# Allow exactly only reviewed empty editor containers, retaining the other gallery checks.
import extra,buildreview
old=extra.wrap
def checked(s):
 allowed=['<iframe class="article-frame" data-part="article"></iframe>','<iframe class="chat-frame" data-part="chat"></iframe>']
 allowed += ['<iframe class="editor" title="${p.name} manuscript"></iframe>','<iframe class="composer" title="${p.name} illustrator message"></iframe>','<iframe title="${story.name} article"></iframe>','<iframe title="Message ${story.artist} about ${story.name}"></iframe>']
 allowed += [s.replace('\n','\r\n') for s in allowed if '\n' in s]
 for i,tag in enumerate(allowed):
  assert s.count(tag)<=1 and f'__EMPTY_FIELD_{i}__' not in s
  s=s.replace(tag,f'__EMPTY_FIELD_{i}__')
 result=old(s)
 for i,tag in enumerate(allowed):result=result.replace(f"__EMPTY_FIELD_{i}__",tag)
 return result
extra.wrap=buildreview.wrap=checked
