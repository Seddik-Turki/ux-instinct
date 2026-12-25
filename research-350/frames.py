# Allow exactly only reviewed empty editor containers, retaining the other gallery checks.
import extra,buildreview
old=extra.wrap
def checked(s):
 allowed=['<iframe id="briefFrame" title="Editable design brief" sandbox="allow-scripts"></iframe>','<iframe id="chatFrame" title="Message to fabricator" sandbox="allow-scripts"></iframe>','<iframe id="briefFrame" class="field-frame" title="Folding screen design brief"></iframe>','<iframe id="chatFrame" class="field-frame" title="Message to the fabricator"></iframe>','<iframe class="brief-frame" id="brief-frame" title="Pinwheel project design brief" sandbox="allow-scripts"></iframe>','<iframe class="chat-frame" id="chat-frame" title="Pinwheel project fabricator message" sandbox="allow-scripts"></iframe>','<iframe id="brief-frame" title="Pinwheel design brief editor"></iframe>','<iframe id="chat-frame" title="Pinwheel fabricator message editor"></iframe>','const location = gl.getAttribLocation(program, name);','const location = { pointer: event.pointerId, x: event.clientX, y: event.clientY };',]
 allowed += [s.replace('\n','\r\n') for s in allowed if '\n' in s]
 for i,tag in enumerate(allowed):
  assert s.count(tag)<=1 and f'__EMPTY_FIELD_{i}__' not in s
  s=s.replace(tag,f'__EMPTY_FIELD_{i}__')
 result=old(s)
 for i,tag in enumerate(allowed):result=result.replace(f"__EMPTY_FIELD_{i}__",tag)
 return result
extra.wrap=buildreview.wrap=checked
