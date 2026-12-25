from pathlib import Path
import sys,json,importlib.util
positive=[
 'Show the furniture names and positions in a list.',
 'Add a scene tree for choosing the pieces.',
 'Use an object browser showing the pieces in the room.',
 'Include a scene hierarchy with one row for each object.',
 'Provide an outliner of placed furniture.',
 'Include a layers panel for selecting objects.',
 'Show the placed items in an inventory panel.',
 'Add a sidebar of furniture names.',
 'Use a roster of placed objects.',
 'Each piece has a named row in the inspector.',
 'Show the object names and coordinates in a table.',
 'The left pane lists each selected prop by name.'
]
negative=[
 'Include a to-do list for the designer.',
 'Add a list of saved camera angles.',
 'Add a sidebar of keyboard shortcuts.',
 'Display a roster of visiting guests.',
 'Show material prices in a sidebar.',
 'No object list.',
 'Display a static list of furniture names.',
 'Add a list of room presets.',
 'Include a tree in the garden.',
 'Use a coffee table and a chair.',
 'Add a layers panel for changing wall finishes.',
 'Add a product browser of furniture available for purchase.',
 'Show a scene tree with read-only labels. Pointer only.',
 'Show a scene tree diagram in the tutorial.',
 'A sidebar for camera controls.',
 'Use a list of rendering options.'
]
stem='Build a 3D room planner. Users can drag furniture across the floor and switch between top and perspective views. '
for n in sys.argv[1:] or ['174']:
 path=Path('../research-'+n+'/release/package/route.py')
 spec=importlib.util.spec_from_file_location('route',path)
 r=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(r)
 rows=[]
 for i,case in enumerate(positive+negative):
  q=stem+case
  h=r.guidance(q,True)
  k='Arrow keys nudge' in h
  rows.append(dict(i=i,case=case,want=i<len(positive),active=k,ids=r.plan(q)[0],hint=h))
  if k!=(i<len(positive)):print(i,r.object_rows(q),r.plan(q)[0])
 Path('cases-'+n+'.json').write_text(json.dumps(rows,indent=2))
 print(n,sum(x['want'] and x['active'] for x in rows),sum(not x['want'] and x['active'] for x in rows))
