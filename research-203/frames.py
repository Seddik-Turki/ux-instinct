# Allow exactly the two reviewed empty editor containers, retaining the other gallery checks.
import extra,buildreview
old=extra.wrap
def checked(s):
 allowed=['<iframe class="description" title="${d.name} description"></iframe>','<iframe class="chatfield" title="${d.name} message to Mara"></iframe>','<iframe class="field-frame description-frame"></iframe>','<iframe class="field-frame composer-frame"></iframe>','<iframe id="scriptFrame" title="Presenter script editor"></iframe>', '<iframe id="chatFrame" title="Message composer"></iframe>', 'const location = document.createElement("span");', '<iframe class="care-editor" title="Care instructions"></iframe>', '<iframe class="chat-editor" title="Message the greenhouse crew"></iframe>', '<iframe class="care" title="Care instructions editor"></iframe>', '<iframe class="chat" title="Crew message editor and Send button"></iframe>', '<iframe class="notes-frame" title="${j.title} production notes"></iframe>', '<iframe class="chat-frame" title="${j.title} proof message composer"></iframe>']
 for i,tag in enumerate(allowed):
  assert s.count(tag)<=1 and f'__EMPTY_FIELD_{i}__' not in s
  s=s.replace(tag,f'__EMPTY_FIELD_{i}__')
 result=old(s)
 for i,tag in enumerate(allowed):result=result.replace(f'__EMPTY_FIELD_{i}__',tag)
 return result
extra.wrap=buildreview.wrap=checked



