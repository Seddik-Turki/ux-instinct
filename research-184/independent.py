import json,sys
from pathlib import Path
sys.path.insert(0,'release')
from package import route
tests=[
 ('Build a 3D exhibit editor. Move each display by dragging and select objects from an outliner.',True),
 ('Make a 3D theatre planner. Drag set pieces and choose them in the scene hierarchy.',True),
 ('Build a 3D room editor with draggable models. Add a scene tree for selecting models.',True),
 ('Build a 3D stage planner. Drag props around the stage. The left pane lists props with coordinates.',True),
 ('Build a 3D campsite planner. Drag tents between plots. Show all placed tents in an inventory panel.',True),
 ('Build a 3D room planner. Drag furniture on the floor and show the object browser.',True),
 ('Make a 3D editor with a static scene hierarchy. Drag parts using the mouse only.',False),
 ('Build a 3D stage planner. Drag props. Show a list of lighting presets.',False),
 ('Build a 3D garden planner. Drag ornamental trees around a pond. Include a tree in each corner.',False),
 ('Create a 3D room with draggable objects. Include a read-only object browser.',False),
 ('Build a 3D stage viewer. Drag to orbit. Use a scene tree to toggle visibility.',False),
 ('Create a tutorial for dragging meshes and using an object browser in a 3D editor.',False)]
rows=[]
for q,want in tests:
 h=route.guidance(q,True)
 active='Arrow keys nudge' in h
 rows.append(dict(prompt=q,want=want,active=active,hint=h,topics=route.plan(q)[0]))
 if active!=want:print(len(rows),want,rows[-1]['topics'])
Path('independent.json').write_text(json.dumps(rows,indent=2))
print(sum(r['active']==r['want'] for r in rows),len(rows))
