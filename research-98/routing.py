from study import *
import importlib.util
def mod(n):
 path=root/n/'route.py'
 s=importlib.util.spec_from_file_location(n,path)
 m=importlib.util.module_from_spec(s)
 s.loader.exec_module(m)
 return m
old,new=map(mod,['candidate','fix'])
positive=[
 prompt('stage1'),
 'Build a 3D trade fair planner. Drag each booth across the expo floor.',
 'Create a WebGL lab layout editor. Drag a microscope along the workbench.',
 'Create a 3D train yard. Users reposition wagons within the grid.',
 'Build a 3D logistics app. Drag a pallet onto the loading platform.',
 'Build a 3D marina editor where I can drag a winch around the deck.',
 'Build a 3D wildlife planner. Reposition enclosures across the terrain.',
 'Build a 3D diorama. Allow dragging tiny trees over the ground plane.']
negative=[
 'Drag the camera around the stage floor.',
 'Drag a finger across the stage floor to orbit.',
 'Drag the pointer across the grid to pan.',
 'Do not drag instruments onto the platform.',
 'Automatically reposition a microphone on the stage.',
 'Show a static preview. Drag a microphone around the stage.',
 'Drag a label across the grid.',
 'Drag sliders around the stage.',
 'Disable dragging instruments on the deck.',
 'Never let visitors drag the speaker onto the stage.',
 'Drag a piano in the inventory list.',
 'Drag the backdrop to pan around the stage.',
 'Drag a microphone into a playlist.',
 'Drag to rotate the stage.',
 'Drag tracks around a timeline.',
 'Move the camera behind the booth.']
cases=[(x,True) for x in positive]+[('Build a 3D viewer. '+x,False) for x in negative]+[('Build a schedule. Drag shifts around the grid.',False)]
rows=[]
for q,want in cases:
 a,b=[m.plan(q)[0] for m in (old,new)]
 ok=('manipulation' in b)==want
 if not ok:print('miss',q,a,b)
 rows.append(dict(prompt=q,want=want,old=a,new=b,ok=ok))
print(sum(x['ok'] for x in rows),len(rows))
(root/'routing.json').write_text(json.dumps(rows,indent=2))

