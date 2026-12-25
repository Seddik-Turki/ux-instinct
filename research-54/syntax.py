from review import *
import subprocess
bad=[]
for f in sorted(out.glob('*.html')):
 assert read(f.with_suffix('.json'))['output']==pilot.sha(f.read_bytes())
 scripts=re.findall(r'<script[^>]*>([\s\S]*?)</script>',f.read_text(encoding='utf8'),re.I)
 assert scripts
 for s in scripts:
  r=subprocess.run(['node','--check','-'],input=s,encoding='utf8',capture_output=True)
  if r.returncode:
   assert "SyntaxError: Unexpected token ')'" in r.stderr and '[stdin]:84' in r.stderr
   bad.append(f.stem)
assert bad==['folio-sol-r2-skill']
stem=bad[0]
path=root/(stem+'-actions.json')
backup=root/('before-startup-'+path.name)
if not backup.exists():backup.write_bytes(path.read_bytes())
data=read(backup)
for w in ('390','1280'):
 observed=read(root/(stem+'-layout.json'))[stem+w]['errors']
 assert observed==["Unexpected token ')'"]
 assert data[w]['immediate']['errors']==data[w]['interruption']['errors']==observed
 data[w]['startup_failure']=True
path.write_text(json.dumps(data,indent=2))
print(stem,'script 1 line 84 and both browser widths confirmed')
