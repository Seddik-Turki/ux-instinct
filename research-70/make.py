import hashlib,json,zipfile,sys,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
p=root.parent/'research-68/UX-Instinct-v2.16.0-preview.zip'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='e20a5ae730e11e54e3656cf9043408d8fc7f01b59424f6fe3698ba98b55f9a10'
with zipfile.ZipFile(p) as base:files={k:base.read(k) for k in base.namelist()}
s=files['package/route.py'].decode()
s=s.replace("moving=r'(?:drop|", "moving=r'(?:slide|sliding|drop|").replace("objects=r'(?:chairs?", "objects=r'(?:cabinets?|shelf|shelves|drawers?|counters?|sofas?|desks?|chairs?")
s=s.replace("not has(r'(?:without|do not|no|disable|skip) '+moving", "not has(r'(?:without|do not|does not|no|disable|skip|cannot|can.t) (?:let (?:users|visitors|shoppers|people) )?'+moving")
s=s.replace('write|writing|compose|edit|record|save|add|keep|continue|draft|resume','write|writing|compose|composing|edit|editing|record|recording|save|add|keep|continue|draft|drafting|resume')
s=s.replace(" if not readonly and has(r'(?:journal",r""" if not readonly and not has(r'(?:no|without|disable|exclude) (?:any )?(?:writing|editing|drafting|composing)',text) and has(r'(?:journal""")
needle=" active={h[3] for h in hits}"
assert s.count(needle)==1
s=s.replace(needle,r""" # Require a writing surface, not a download page for older software.
 if has(r'(?:article|manuscript|recipe|document|text|prose|chapter|story) editor|word processor',text):
  if not readonly and has(r'article editor',text):include('editor')
  if has(r'(?:previous|prior|past|older|earlier) versions?',text) and not has(r'(?:no|without|disable|omit|remove|exclude) (?:any )?(?:previous|prior|past|older|earlier) versions?',text):
   include('versions')
 # Waiting for network access differs from waiting for moderation or a reply.
 pending=r'(?:replies|messages?|posts?) (?:can |should |must |will )?(?:wait|queue|stay queued|remain pending|are held) (?:until|for|till)'
 restored=r'(?:(?:regain|get|gets|regains|recover|recovers) (?:a |the )?(?:signal|reception|connectivity|service|coverage)|(?:network|connectivity|connection|signal|coverage|reception|service) (?:is back|returns?|comes back))'
 if has(r'chat|messengers?|messaging|conversations?|direct messages?|message inbox',text) and has(pending+r'\b[^.;!?]{0,52}\b'+restored,text) and not has(r'(?:no|without|disable|omit) (?:an? )?(?:offline sending|outbox)|online.only',text):
  include('outbox')
"""+needle)
for key in ['package/route.py','ux-instinct/scripts/route.py']:files[key]=s.encode()
files['README.md']=files['README.md'].decode().replace('2.16.0 preview','2.16.1 preview',1).replace('This preview updates the portable skill, project hook and optional compact guide.', 'This preview updates the English selector for queued replies, composing journal entries, earlier document versions and moving furniture in 3D. The optional compact guide is unchanged from 2.16.0.').encode()
if (root/'test_round70.py').exists():files['test_round70.py']=(root/'test_round70.py').read_bytes()
dest=root/'UX-Instinct-v2.16.1-preview.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 z.extractall(root/'release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
