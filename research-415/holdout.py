from cases import *
checks=[
 (True,'Edit the manual. Users can revert to an older edition.'),
 (True,'Maintain editable page copy with version history and a team chat.'),
 (True,'Editable captions, saved editions and a Restore command for the captions.'),
 (True,'Edit the instructions and keep earlier revisions that can be restored.'),
 (True,'Each model has a description editor. Restore a prior version of its description.'),
 (True,'Let authors roll back an article to a previous version.'),
 (True,'Edit two text areas. Load a previous edition of the writing.'),
 (True,'Recover previous editions of the notes while keeping the camera in place.'),
 (False,'Let users restore the camera. Include a text description of software versions.'),
 (False,'History of model versions with a label for each, restore the chosen model.'),
 (False,'Restore saved editions of the 3D case. Add editable notes alongside.'),
 (False,'Edit captions. View and compare earlier versions without rolling back.'),
 (False,'Editable packing list. Only compare saved versions of the text.'),
 (False,'Write a note. Restore a previous version of the 3D model.'),
 (False,'An editable text label says "Restore a saved edition".'),
 (False,'Show editable article text and version history, no rollback or restore.'),
]
if __name__=='__main__':
 m=load(root/'candidate/route.py')
 rows=[]
 for expected,t in checks:
  q=base+t+tail
  s=m.guidance(q,True)
  rows.append([expected,'Restore text editions' in s,len(s),t])
 print([r for r in rows if r[0]!=r[1]])
 Path('holdout.json').write_text(json.dumps(rows,indent=2))
