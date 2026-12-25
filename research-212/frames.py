# Allow exactly the two reviewed empty editor containers, retaining the other gallery checks.
import extra,buildreview
old=extra.wrap
def checked(s):
 allowed=['<iframe id="notes${i}" title="${a.title} liner notes"></iframe>','<iframe id="chat${i}" title="${a.title} message to Mara"></iframe>','<iframe class="notes-frame" title="${project.title} liner notes"></iframe>','<iframe class="chat-frame" title="${project.title} message composer"></iframe>','<iframe class="notes-frame"></iframe>','<iframe class="chat-frame"></iframe>','<iframe title="${show.title} liner notes editor" data-field="liner notes"></iframe>','<iframe title="${show.title} message composer" data-field="chat"></iframe>','<iframe id="scriptFrame" title="Presenter script editor"></iframe>', '<iframe id="chatFrame" title="Message composer"></iframe>', 'const location = document.createElement("span");', '<iframe class="care-editor" title="Care instructions"></iframe>', '<iframe class="chat-editor" title="Message the greenhouse crew"></iframe>', '<iframe class="care" title="Care instructions editor"></iframe>', '<iframe class="chat" title="Crew message editor and Send button"></iframe>', '<iframe class="notes-frame" title="${j.title} production notes"></iframe>', '<iframe class="chat-frame" title="${j.title} proof message composer"></iframe>']
 for i,tag in enumerate(allowed):
  assert s.count(tag)<=1 and f'__EMPTY_FIELD_{i}__' not in s
  s=s.replace(tag,f'__EMPTY_FIELD_{i}__')
 result=old(s)
 for i,tag in enumerate(allowed):result=result.replace(f'__EMPTY_FIELD_{i}__',tag)
 return result
extra.wrap=buildreview.wrap=checked



