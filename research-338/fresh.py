from pathlib import Path
s=Path('holdout.py').read_text()
qs=[
'Create a 3D carpentry workspace. Let staff drag tools across a workbench, edit assembly notes and chat with the workshop lead.',
'Build a browser-based 3D store layout editor with movable shelves and a staff chat. Let managers edit a guide for each aisle.',
'Build a 3D model editor. Users can rotate parts, write technical notes and chat with other designers.',
'Make a WebGL playground where students can move cubes, write their solutions and chat with classmates.',
'Create a 3D expo booth editor. Reposition lights and write the lighting brief. Provide chat with attachments.',
'Build a 3D CAD workspace with draggable parts, a document editor and direct messages.',
'Build a 3D theatre planner. Drag set pieces across the stage. Include a chat room, an editable run sheet and offline mode.',
'Create an interactive 3D apartment design app. Customers drag furniture around rooms, edit a project brief and discuss it with designers via chat.',
'Build a 3D stage designer with movable lights. Skip team messaging.',
'Create a 3D view with chat and draggable labels. All furniture stays fixed.',
'Build a 3D room editor with movable chairs and a chat button that links to a support site.',
'Make a 3D vehicle inspector. Let users drag to orbit the model and chat with the dealer.',
'Build a WebGL editor with moveable furniture and chat disabled.',
'Create a 3D meeting room with video chat. Arrange participant cards in a sidebar.',
'Make a 3D globe. Pan, drag to rotate and chat with friends.',
'Create a 3D floor planner with draggable desks. Do not include a chat window.']
s=s[:s.index('qs=')]+'qs='+repr(qs)+'\n'+s[s.index('print(hashlib'):].replace('holdout-','fresh-')
exec(s)
