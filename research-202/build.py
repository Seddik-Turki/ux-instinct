from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-199').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='2aae858ddf1350ae0dc1003c1875aeb315133d5c01297380d9b72074048cca8d'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
s=data['package/route.py'].decode()
anchor=" # Distinguish a requested illustration from artwork inside a working app."
assert s.count(anchor)==1
rule=r"""
 # Artwork enumerated as a per-item asset can coexist with working text editors.
 unit=r'(?:each|every) (?:[\w-]+ ){1,2}'
 item_art=rf'(?:give {unit}|{unit}(?:gets|has) |(?:add|include) )'+r'(?:an?|the|its own) (?!(?:[\w-]+ ){0,2}(?:ui|editor|app|screen|dialog|interface|dashboard|chat|workspace|site|page|form|window|mockup)\b)(?:[\w-]+ ){0,3}illustration'
 text=re.sub(r'\b'+item_art+r'(?=[.,;!]|$| and\b| with (?:an? )?(?:caption|title|price|label|legend)\b| to (?:each|every) [\w-]+\b)','include artwork',text)
"""
s=s.replace(anchor,anchor+rule)
s=s.replace(r'give each [\w-]+)', r'give (?:each|every) (?:[\w-]+ ){0,1}[\w-]+)')
for n in ['package/route.py','ux-instinct/scripts/route.py']:data[n]=s.encode()
for n in ['README.md','INSTALL.md']:data[n]=data[n].replace(b'2.17.42 candidate',b'2.17.43 candidate')
data['test_assets.py']=Path('test_assets.py').read_bytes()
dest='UX-Instinct-v2.17.43-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
