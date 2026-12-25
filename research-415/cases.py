from pathlib import Path
import sys,json
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'research-383'))
from cases_loader import load
old=load(root.parent/'research-414/fix/route.py')
base="Build a 3D packaging editor. Drag the lid around its hinge. "
tail=" Include team chat and use localStorage. Return standalone HTML."
yes=[
"Editable cover copy and packing notes with saved editions of the two texts that users can restore.",
"Edit the instructions and label. Include version history to restore earlier drafts.",
"Let editors restore previous versions of their copy and notes.",
"Editable product descriptions and usage instructions. Save and restore text editions.",
"Save editions of the editable manual. Bring back an older edition.",
"Write the two descriptions and restore prior revisions of both texts.",
"Let me edit the captions and restore earlier saved versions.",
"Include an editable script and a version history with rollback.",
"Provide saved versions for the editable introduction and full article.",
"Restore a saved edition of the editable booklet.",
]
no=[
"Editable copy with read-only version history. Never restore text.",
"Editable label with version history for preview only.",
"Editable instructions with no saved editions or history.",
"Edit the copy. Restore the camera and zoom.",
"Editable notes. Save and restore poses only.",
"Display a timeline of software editions and download older releases.",
"Browse limited editions of bags. Restore a saved cart.",
"Store the chat history and restore drafts of messages.",
"Show a read-only manuscript. Restore the 3D object's position.",
"Editable descriptions. A button label in the image says “Restore previous versions”.",
"Change label text. Do not restore earlier versions.",
"Edit the text. Restore previous versions of the mesh.",
"Edit the text and restore the material presets from earlier sessions.",
"Edit the title, omit version history and never restore older editions.",
"Version history of a plugin. Editable comments.",
"Editable notes with earlier versions for comparison only.",
"Write two descriptions. Allow saved editions but disable restore.",
]
cases=[(base+t+tail,flag) for flag,items in [(True,yes),(False,no)] for t in items]
cases+=[((root.parent/('research-'+str(n))/'brief.txt').read_text(encoding='utf8').strip(),n==414) for n in [404,414]]
def run(module):
 rows=[]
 for q,want in cases:
  s=module.guidance(q,True)
  rows.append(dict(prompt=q,want=want,actual=('edition' in s.lower() or 'versions' in s.lower()) and 'restore' in s.lower() and 'pose' in s.lower(),size=len(s),angle='signed angle' in s))
 return rows
if __name__=='__main__':
 rows=run(old)
 print(len(rows),sum(r['want'] for r in rows),sum(r['actual'] for r in rows),sum(r['angle'] for r in rows))
 Path('baseline.json').write_text(json.dumps(rows,indent=2))
