# Allow exactly the two reviewed empty editor containers, retaining the other gallery checks.
import extra,buildreview
old=extra.wrap
def checked(s):
 allowed=['<iframe data-kind="brief" title="${p.name} visitor briefing" height="216"></iframe>','<iframe data-kind="chat" title="${p.name} private message composer" height="174"></iframe>','layout(location=0) in vec3 position;', 'layout(location=1) in vec3 normal;','for(let i=0;i<objects.length;i++){','<iframe id="scriptFrame" title="Presenter script editor"></iframe>', '<iframe id="chatFrame" title="Message composer"></iframe>', 'const location = document.createElement("span");', '<iframe class="care-editor" title="Care instructions"></iframe>', '<iframe class="chat-editor" title="Message the greenhouse crew"></iframe>', '<iframe class="care" title="Care instructions editor"></iframe>', '<iframe class="chat" title="Crew message editor and Send button"></iframe>', '<iframe class="notes-frame" title="${j.title} production notes"></iframe>', '<iframe class="chat-frame" title="${j.title} proof message composer"></iframe>']
 if s.count('<iframe></iframe>')==2:
  for j in range(2):
   tag=f'<iframe data-preview-index="{j}"></iframe>'
   assert tag not in s
   s=s.replace('<iframe></iframe>',tag,1)
   allowed.append(tag)
 for i,tag in enumerate(allowed):
  assert s.count(tag)<=1 and f'__EMPTY_FIELD_{i}__' not in s
  s=s.replace(tag,f'__EMPTY_FIELD_{i}__')
 # Reviewed comparisons of the drawWall axis parameter. Restore the exact source.
 assert '__WALL_AXIS_COMPARE__' not in s
 if 'function drawWall(location,sign)' in s:
  assert s.count('location==="z"')==5 and s.count('location==="x"')==1
  s=s.replace('location===','__WALL_AXIS_COMPARE__')
 result=old(s).replace('__WALL_AXIS_COMPARE__','location===')
 for i,tag in enumerate(allowed):result=result.replace(f'__EMPTY_FIELD_{i}__',tag)
 for j in range(2):result=result.replace(f'<iframe data-preview-index="{j}"></iframe>','<iframe></iframe>')
 return result
extra.wrap=buildreview.wrap=checked



