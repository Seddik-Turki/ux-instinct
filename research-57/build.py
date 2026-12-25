from pathlib import Path
import json,zipfile,hashlib,sys,subprocess
root=Path(__file__).resolve().parent
src=root.parent/'research-50/UX-Instinct-v2.13.8-review.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(src.read_bytes())=='f862ab98b4bdd33fd9a35c92fb7e080cc64b162575112d6a5211d1f3f40d8787'
with zipfile.ZipFile(src) as z:files={k:z.read(k) for k in z.namelist()}
text=files['package/route.py'].decode()
snippet=(root/'phrasing.txt').read_text(encoding='utf8')
snippet+=(root/'concepts.txt').read_text(encoding='utf8')
text=text.replace("return bool(has(r'delete|",r"return bool(has(r'save (?:my |the |our )?(?:form|answers|progress)|zoom|center|centre|focus on|help me (?:find|search|look up)|delete|")
text=text.replace('noninteractive|static ',r'noninteractive|(?:still|static) (?:web |display |banner )?ad(?:vertisement)?|static ')
text=text.replace(".lower().replace(", """.lower().replace('’',"'").replace(""")
text=text.replace(' hits=[]',r""" if has(r'model',text) and has(r'inspect\w*|assembly|rendered',text) and has(r'parts?|pieces?|components?',text) and has(r'click|tap|pick|select',text):
  scene=True
 hits=[]""",1)
pos=text.index(' if requested(',text.index(' def related('))
text=text[:pos]+snippet+text[pos:]
text=text.replace('earlier revisions?|compare drafts?',r'earlier revisions?|(?:browse|inspect|view|compare) (?:earlier|prior|older|previous) versions?|compare drafts?')
text=text.replace(" scene=bool(has(",r""" # Product descriptions and reporting tasks do not imply the pictured workflow.
 # Remove the described product only. Other page controls still need checks.
 text=re.sub(r'\b(?:(?:marketing|sales|landing|promotional) (?:page|site|website) (?:for|about|advertising|promoting)|(?:screen ?shots?|photographs?|still images?) of)\s+[^,.;!?]*?(?=\s+(?:with|including|plus|and (?:add|include|build|implement|wire|embed))\b|[,.;!?]|$)',' ',text)
 if has(r'(?:analytics|reporting|annual|monthly|weekly) (?:screen|report|dashboard|chart)|(?:chart|report) (?:on|about|of)',text) and has(r'autosave (?:usage|adoption|errors?|failures?|statistics)',text):
  text=text.replace('autosave ','')
 text=re.sub(r'\bversion history (?=(?:of|for) (?:a |the )?(?:downloadable |released )?(?:software|package|plugin|driver)\b)','release list ',text)
 text=re.sub(r'\b(?:without|no|omit|exclude|disable|avoid|skip|do not add) (?:a |the |any )?(?:direct messaging|private messaging|dms|chat widget|chat composer)\b',' ',text)
 text=re.sub(r'\bthree[ -]dimensional\b','3d',text)
 scene=bool(has(""")
assert files['package/route.py']==files['ux-instinct/scripts/route.py']
for key in ('package/route.py','ux-instinct/scripts/route.py'):
 files[key]=text.encode()
checks={'briefs':'652aed8265f741699c343bf3491d0ae7a29f3d745bdb4865438f05d07a131464','challenge':'67982792e007a4806c089b1926dce59c55b5594ff3e862a52107351c01a33f9d'}
cases=[]
for name,digest in checks.items():
 raw=(root/(name+'.json')).read_bytes()
 assert sha(raw)==digest
 cases+=json.loads(raw)
cases.extend([['validation','Build a landing page for a live chat product with a signup form.'],['chat','Make a marketing page with an embedded live chat widget.'],['!chat','Create an inbox with no direct messaging.'],['edits','Make a journal that saves all changes automatically.'],['reviewedits','Build a proofreader for an article about pricing with suggested rewrites to approve.']])
cases.extend([['!manipulation','Move and rotate the camera around the selected object in a 3D viewer.'],['!edits','Show the saved answers in a questionnaire.'],['!findmessage','Make a chat panel to find a member by username.'],['!editor','Build an online library to read novels.'],['!outbox','Build chat with an offline presence indicator.'],['!framing','Make a 3D app with zoom on the whole scene.'],['!chat','Make a static banner ad for a messenger.'],['editor','Create a tool to compose a book.'],['edits','Save my answers as I work.'],['manipulation','Build a 3D studio to position and spin objects.']])
files['test_phrasing.py']=("""import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class NaturalLanguage(unittest.TestCase):
 def test_surfaces(self):
  for key,q in """+repr(cases)+""":
   with self.subTest(q=q,topic=key):
    ids,text=route.select(q)
    self.assertEqual(key.lstrip('!') in ids,not key.startswith('!'))
    self.assertLessEqual(len(text),1450)
    self.assertLessEqual(len(ids),4)
""").encode()
for k in ['README.md','INSTALL.md']:
 s=files[k].decode('utf8').replace('2.13.8 review candidate','2.14.0 preview').replace('2.13.8 preserves','2.14.0 preserves')
 s=s.split('The 2.13.8 candidate adds')[0].rstrip()
 s+="""

## English routing preview

This preview keeps the 2.13.8 behavior cards. It recognizes more ways of describing private conversations, delayed delivery, proposed wording, ongoing saves and parts in a 3D scene. The router separates descriptions of a product on its marketing page from actionable features on that page.

Try these requests with the preview command.

- Add DMs to the club roster.
- Make a proofreading desk for a publisher with accept and reject buttons on each proposed change.
- Build a 3D instrument explorer with a tree of components.

Inspect the selected topics and skip anything the product does not support. Router tests measure which advice is selected. They cannot establish that the host invokes the skill, that generated code works or that a design is preferred.
"""
 files[k]=s.encode()
for k,b in files.items():
 p=root/'release'/k
 p.parent.mkdir(exist_ok=True,parents=True)
 p.write_bytes(b)
print(sha(text.encode()))
subprocess.run([sys.executable,'-X','utf8','-m','unittest','discover'],cwd=root/'release',check=True)

