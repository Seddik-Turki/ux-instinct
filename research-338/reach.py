from pathlib import Path
import importlib.util,sys,csv
pairs=[
('museum','Build a 3D gallery planner. Curators drag sculptures across the floor, edit exhibit labels and chat with lenders.'),
('theatre','Build a 3D rehearsal workspace. Move props around the stage. Let writers revise the script and message the director.'),
('home','Build a 3D furniture planner where I can drag chairs across the floor, edit room notes and chat with clients.'),
('garden','Create an interactive 3D garden layout tool. Reposition planters on the ground, write care instructions and discuss designs in a group chat.'),
('factory','Develop a 3D workshop editor. Staff drag machines across the floor and update the safety manual. Include a team chat.'),
('level','Create a WebGL level editor with draggable objects, an editable mission description and chat with the level designer.'),
('tabletop','Make a 3D tabletop studio. Move tokens around the board, edit the campaign journal and chat with other players.'),
('booth','I need a 3D event planner where I can drag booths around the hall, write a proposal and exchange messages with vendors.'),
('studio','Create a three-dimensional studio. Drag lights onto the stage, edit the shooting script and chat with the producer.'),
('lab','Build a 3D lab layout app with draggable furniture, an editable project brief and a chat panel.'),
('stage','Build a 3D stage designer. Drag props across the stage, revise stage notes and chat with the stage manager. Support threaded replies.'),
('catalog','Build a 3D exhibition editor. Drag objects across the floor and edit the catalog copy. Let staff chat with photo attachments.')]
exclude=['Build a 3D read-only gallery viewer with a chat panel and drag to orbit.','Build a chat app for discussing 3D scenes. Users drag files into the composer.','Build a 3D design viewer. Move the camera and chat with the editor.','Write a script to export chat from a 3D editor.','Build a 3D room editor. Drag tables across the floor. No chat or messaging.','Add chat to a 3D browser. Drag the chat panel across the floor.','Build a 3D room editor with chat. No object dragging.','Create a 3D text animation with no chat. Drag the camera around the room.']
for ver in sys.argv[1:]:
 spec=importlib.util.spec_from_file_location('m'+ver,Path('../research-'+ver+'/release/package/route.py'))
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 rows=[]
 for k,q in pairs+[(str(i),q) for i,q in enumerate(exclude)]:
  hits=set()
  ids,_,scene,detail=m.plan(q,matched=hits)
  h=m.guidance(q,True)
  good='screen axes' in h and 'remote Send' in h
  rows.append([k,q,' '.join(sorted(hits)),scene,' '.join(detail),len(h),good])
  print(k,good,' '.join(sorted(hits)),detail,len(h))
 with open('reach-'+ver+'.csv','w',newline='') as stream:csv.writer(stream).writerows(rows)
