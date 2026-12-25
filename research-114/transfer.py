import json,importlib.util
from pathlib import Path
def load(n):
 p=Path('../research-'+str(n)+'/release/package/route.py')
 spec=importlib.util.spec_from_file_location('v'+str(n),p)
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 return mod
routes=[load(113),load(114)]
cases=[
(1,'Create a 3D room designer with a list of furniture. Drag chairs and tables and edit the room title.'),
(1,'Build a 3D floor planner. Drag each fixture into place. A sidebar shows all the fixtures.'),
(1,'Build a 3D stage. Drag the speakers around, rename the venue and see speaker positions in a table.'),
(1,'Create a 3D planner with a roster of players. Let coaches drag players on the pitch and edit the lineup name.'),
(1,'Build a 3D stand designer. Move the objects around on the floor and list their coordinates.'),
(1,'Build a 3D campsite layout. The user can drag tents across the grass. Show tent names in a sidebar.'),
(1,'Build a 3D furniture editor. Reposition the sofa and lamp by dragging. Include a list of furniture.'),
(1,'Create a 3D scene with draggable objects and a list of their positions.'),
(0,'Build a 3D room scene with furniture. Drag to orbit the camera. List all the objects.'),
(0,'Build a 3D kitchen planner with a shopping list. Drag each appliance around the kitchen. No keyboard controls.'),
(0,'Build a 3D editor with draggable objects. No list.'),
(0,'Build a 3D scene with a read-only table of part names. Allow mouse-only dragging of parts.'),
(0,'Build a table of moves from a chess tournament. Include a 3D board.'),
(0,'Build a 3D interactive museum. Drag the model to rotate the view. A sidebar lists ticket prices.'),
(0,'Build a 3D apartment designer. Drag furniture on the floor. A sidebar shows mortgage rates.'),
(0,'Build a 3D dining room. Drag chairs around a table.'),
(0,'Build a 3D room. Move the furniture. Show a list of available paint colors.'),
(0,'Build a 3D studio. Drag each instrument on stage. A sidebar shows a playlist.')]
rows=[]
for expected,q in cases:
 result=['Make existing object names' in m.guidance(q,True) for m in routes]
 rows.append(dict(q=q,expected=expected,results=result,topics=routes[1].plan(q)[0]))
 if result[-1]!=expected:print(result[-1],q,rows[-1]['topics'])
Path('transfer.json').write_text(json.dumps(rows,indent=2))
print([sum(x['results'][j]==x['expected'] for x in rows) for j in range(2)])
