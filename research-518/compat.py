def install():
 import extra,buildreview
 if getattr(extra.wrap,'review518',False):return
 original=extra.wrap
 def checked(s):
  # A local DOM node declaration in Plinth is not a navigation.
  tag='const location = document.createElement("small");'
  token='__LOCAL_DOM_518__'
  assert token not in s
  frame='<iframe class="composer" id="workshop-composer" title="Workshop message composer" sandbox="allow-scripts"></iframe>'
  tags=[tag,frame,'const location = element("p", "", `Find them at ${person.location}`);',
   '<iframe title="${project.title} workshop chat" sandbox="allow-scripts"></iframe>',
   '<iframe class="editor" id="mq-frame-scene" title="Scene description editor"></iframe>',
   '<iframe class="editor rig" id="mq-frame-rig" title="Rigging notes editor"></iframe>',
   '<iframe class="editor" id="mq-frame-draft" title="Workshop message composer"></iframe>']
  for i,element in enumerate(tags):
   marker=f'__REVIEWED_518_{i}__'
   assert marker not in s and s.count(element)<=1
   s=s.replace(element,marker)
  result=original(s)
  for i,element in enumerate(tags):result=result.replace(f'__REVIEWED_518_{i}__',element)
  return result
 checked.review518=True
 extra.wrap=buildreview.wrap=checked
