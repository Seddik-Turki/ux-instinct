from cases import load,Path,json
lead="Build a 3D studio layout editor with draggable pieces on a floor and an orbit camera. "
yes=["Include a scenic inventory with X and Z coordinates.","A fixture inventory should show each light's position.","Show a stage prop inventory and display XYZ positions.","Show the positions in the scenery inventory.","Give each set element's coordinates in the inventory.","The furniture inventory displays positions in cm.","Keep a decor inventory with floor coordinates.","Show an equipment inventory with X/Z per row.","Give the inventory a column for each prop's coordinates.","Build an inventory showing where each model sits.","Show X/Z in an obstacle inventory.","Add an inventory of props with their positions."]
no=["Create a prop inventory for rentals with pickup locations.","Add a furniture inventory with shop coordinates.","Add a locked exhibit inventory with live coordinates.","No inventory. Show coordinates on the floor.","Add a prop inventory, then show positions on the canvas only.","Include a read-only stage prop inventory with positions.","Add an equipment inventory of prices. Display the camera coordinates separately.","Show a materials inventory listing each sample's coordinates.","Add an inventory of object prices with warehouse locations.","Show a prop inventory with no coordinates.","Use a static furniture inventory. Show camera positions in a menu.","Show a printable inventory of parts with fixed coordinates."]
if __name__=='__main__':
 for n in [346,349]:
  route=load(n)
  rows=[]
  for x in yes+no:
   h=route.guidance(lead+x,True)
   rows.append(dict(prompt=x,want=x in yes,got='Arrow keys nudge selection' in h,chars=len(h)))
  print(n,sum(r['got'] for r in rows[:12]),sum(r['got'] for r in rows[12:]))
  print([x['prompt'] for x in rows if x['want']!=x['got']])
  Path('challenge-'+str(n)+'.json').write_text(json.dumps(rows,indent=2))





