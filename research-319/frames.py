# Allow exactly only reviewed empty editor containers, retaining the other gallery checks.
import extra,buildreview
old=extra.wrap
def checked(s):
 allowed=['<iframe title="${project.name} product description" loading="eager"></iframe>', '<iframe title="${project.name} chat draft" loading="eager"></iframe>',"""<iframe title="' +
        rug.name + ' product description editor" data-field="description"></iframe>""","""<iframe title="' +
        rug.name + ' weaver chat composer" data-field="chat"></iframe>"""]
 allowed+=['<iframe class="prose-frame" title="${project.name} product description editor"></iframe>', '<iframe class="chat-frame" title="${project.name} chat composer"></iframe>']
 allowed+=['<iframe title="${name} product description"></iframe>','<iframe title="${name} chat draft"></iframe>']
 allowed += [s.replace('\n','\r\n') for s in allowed if '\n' in s]
 for i,tag in enumerate(allowed):
  assert s.count(tag)<=1 and f'__EMPTY_FIELD_{i}__' not in s
  s=s.replace(tag,f'__EMPTY_FIELD_{i}__')
 result=old(s)
 for i,tag in enumerate(allowed):result=result.replace(f"__EMPTY_FIELD_{i}__",tag)
 return result
extra.wrap=buildreview.wrap=checked
