from pathlib import Path
import importlib.util,json
lead='Build a 3D exhibition planner. Drag exhibits across the pavilion floor and orbit the camera. '
yes=[Path('../research-307/brief.txt').read_text().strip()]
for u in ['in metres','in meters','in m','in feet','in millimetres','in centimeters','in cm','(m)','(ft)','[mm]','in inches','in ft','(metres)']:
 for a in ["Show each exhibit's live X and Z coordinates {} in an exhibit inventory.",'Show the positions {} of all objects in the inventory.','Give each prop’s coordinates {} on the inventory.']:
  yes.append(lead+a.format(u))
no=[lead+t for t in ['Show camera coordinates in metres in an exhibit inventory.', 'Show GPS locations in meters in the exhibit inventory.', 'Show warehouse positions in feet in the furniture inventory.', 'Show each fixture’s coordinates in metres in a printed inventory.', 'Do not show exhibit coordinates in metres in an inventory.', 'No keyboard. List object positions in cm on the inventory.', 'List shelf locations in m on the equipment inventory.', 'Print the camera positions (m) in the exhibit inventory.', 'List positions in cm in an inventory of paint colors.', 'List object positions in metres in an inventory for sales.', 'Show exhibit coordinates in metres in a read-only inventory.', 'Show object coordinates (m) in the inventory for printing only.', 'List supplier locations in meters in the fixture inventory.', 'List stage positions in feet in an inventory of textures.', 'Show exhibit coordinates in meters on the canvas. Include an inventory.', 'List the number of exhibits in the inventory.','Show camera positions in metres in the inventory panel.','Show exhibit coordinates on the canvas only and list prices in an inventory.']]
for rev in [358,361]:
 f=Path('../research-'+str(rev)+'/release/package/route.py')
 if not f.exists():continue
 spec=importlib.util.spec_from_file_location('r'+str(rev),f)
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 rows=[]
 for i,q in enumerate(yes+no):
  h=m.guidance(q,True)
  rows.append(dict(prompt=q,want=i<len(yes),got='Arrow keys nudge' in h,landscape='568x320' in h,size=len(h)))
 print(rev,len(yes),sum(x['got'] for x in rows[:len(yes)]),len(no),sum(x['got'] for x in rows[len(yes):]),max(x['size'] for x in rows))
 if rev==361:print([i for i,r in enumerate(rows) if r['want']!=r['got']])
 Path(f'units-{rev}.json').write_text(json.dumps(rows,indent=2))

