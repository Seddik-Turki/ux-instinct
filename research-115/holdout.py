from pathlib import Path
import json,importlib.util
def load(n):
 path=Path('../research-'+str(n)+'/release/package/route.py')
 spec=importlib.util.spec_from_file_location('mod'+str(n),path)
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 return mod
a,b=load(114),load(115)
cases=[
(1,'A sidebar lists cabinets with their X and Z positions.'),
(1,'Show a table of furniture dimensions.'),
(1,'Put a list of chairs beside a sidebar with camera controls.'),
(1,'Rows in a table show the parts and their locations.'),
(1,'Include a furniture list and a price filter.'),
(1,'Put the coordinates of each chair in the table.'),
(1,'Show names of objects in a sidebar with their prices.'),
(1,'Include a roster of the furniture in the scene.'),
(0,'The chairs are beside a wooden table.'),
(0,'A sidebar displays filters and camera settings.'),
(0,'Add a price list for fabrics.'),
(0,'Add a sidebar for selecting paint colors.'),
(0,'Add a table with the sales data for this store.'),
(0,'Add a list of camera presets.'),
(0,'There is no equipment list.'),
(0,'Display a static furniture list.'),
(0,'Include a read-only sidebar for dimensions.'),
(0,'A shopping list on the left includes chairs.')]
rows=[]
for want,s in cases:
 q='Build a 3D showroom. Drag furniture on the floor. '+s
 v=['Make existing object names' in m.guidance(q,True) for m in [a,b]]
 if v[-1]!=want:print(s,v)
 rows.append(dict(q=q,want=want,v=v))
print([sum(x['v'][j]==x['want'] for x in rows) for j in range(2)])
p=Path('holdout.json')
if not p.exists():p.write_text(json.dumps(rows,indent=2))
else:Path('recheck.json').write_text(json.dumps(rows,indent=2))

