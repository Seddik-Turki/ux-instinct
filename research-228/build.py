from pathlib import Path
import hashlib,zipfile
src=next(Path('../research-225').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='75e7d93be68a11b9836b17a37e5b1340d9352cef87e5e5a88be047c253714cff'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
for n in ['README.md','INSTALL.md']:data[n]=data[n].replace(b'2.17.50 candidate',b'2.17.51 candidate')
for n in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[n].decode()
 # Move brief matching out of the broad field list to require a direct object.
 old=r'|(?:campaign|project|creative|design|client) briefs?'
 assert s.count(old)==1
 s=s.replace(old,'')
 anchor='   target=r'
 mark=s.index(anchor,s.index('def prose_list'))
 s=s[:mark]+r'''   # A brief is editable prose when it is the object, not a setting or an attachment.
   brief=re.match(obj+r'briefs?(?=$|[,.;!?]|\s+(?:and|or|with|for|in|on|from|alongside|using|before|after|via|while|during|within|through|by|per|at)\b)',text[m.end():])
   if brief and not has(r'cost|deadline|color|colour|format|title|link|template|filename|order|sort|status|attachment|metadata|permission|price|comment|review|access|about|how|only|automatically|never|not|of|to|on|in|by',brief[0]):return True
'''+s[mark:]
 old='(?:article|recipe|document|note|report|chapter|story) (?=title|yield|name|tags?|author|metadata|headline|image|photo|icon)'
 assert s.count(old)==1
 s=s.replace(old,old.replace('note|','notes?|').replace('title|','links?|title|'))
 anchor='  # Require an edited essay'
 assert s.count(anchor)==1
 s=s.replace(anchor,r'''  if re.match(r'(?:a |an |the )?(?:short |brief )?(?:intro|introduction) to (?:my |our |the |a )?(?:team|group|channel|colleagues|members|crew|staff)\b',clause.strip()):continue
'''+anchor)
 data[n]=s.encode()
data['test_briefs.py']=Path('test_briefs.py').read_bytes()
dest='UX-Instinct-v2.17.51-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')

