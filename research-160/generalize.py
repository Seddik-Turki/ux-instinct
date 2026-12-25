from pathlib import Path
import importlib.util,json
briefs=[
('aquarium','Build a public aquarium workspace. Keepers revise care instructions and chat with technicians about each tank. Include an illustration of its fish.'),
('menu','Build a daily menu workspace. Chefs revise recipes and chat with servers. Include an illustration of the dish on each card.'),
('library','Create a reading room app. Staff edit book descriptions and chat with volunteers. Each entry has an illustration of the book.'),
('costume','Build a theatre costume desk. Designers edit fitting notes and chat with tailors. Show an illustration of each costume.'),
('press','Build an editorial workspace. Writers edit articles and chat with the desk. Include a small illustration beside each story.'),
('showroom','Build a furniture catalog. Edit product descriptions and chat with buyers. Show an illustration of each item.'),
('plant','Build a plant journal. Write care instructions and chat with fellow gardeners. Include an illustration of the plant.'),
('field','Create a nature study workspace. Edit field notes and chat with researchers. Include an illustration of each specimen.'),
('landing','Create a landing page for a site where staff edit product descriptions and chat with buyers. Include an illustration of the product.'),
('shot','Create a screenshot of a page where people can edit articles and chat with others. Include an illustration of an object.'),
('gallery','Create a photo gallery with exhibit thumbnails. Display each museum gallery number and include a lightbox.'),
('ui-art','Draw an illustration of the product where people write notes and chat with classmates.'),
('static','Create a static illustration of each item in a store app where users edit descriptions and chat.'),
('comments','Create an app for reading article summaries and chatting with the team. Show an illustration of each product.'),
('disabled','Build an editorial tool to edit articles without chat and include an illustration of each item.'),
('manual','Write a tutorial about a workspace where designers edit descriptions and chat with clients. Include an illustration of each product.')]
briefs.extend([('create illustration','Create an illustration of the product where people edit notes and chat with clients.'),('build illustration','Build an illustration of a product where people edit articles and chat with clients.')])
for n in [159,160]:
 path=Path('../research-'+str(n)+'/release/package/route.py').resolve()
 spec=importlib.util.spec_from_file_location('test'+str(n),path)
 route=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(route)
 rows=[]
 for i,(name,msg) in enumerate(briefs):
  ids=route.plan(msg)[0]
  hint=route.guidance(msg,True)
  combined='focused field' in hint and 'sent message' in hint
  rows.append(dict(name=name,prompt=msg,ids=ids,want=i<8,combined=combined,hint=hint))
  if combined!=(i<8):print(n,name,ids,combined)
 Path('external-'+str(n)+'.json').write_text(json.dumps(rows,indent=2))
