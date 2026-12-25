from pathlib import Path
import zipfile,hashlib
src=next(Path('../research-236').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='279c607bc6526180cc5ac6df9ba5779aa7dba3dccbcaceeb1bd25ee57c3e9e97'
with zipfile.ZipFile(src) as z:data={n:z.read(n) for n in z.namelist()}
for n in ['README.md','INSTALL.md']:data[n]=data[n].replace(b'2.17.52 candidate',b'2.17.53 candidate')
for n in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[n].decode()
 s=s.replace('def guidance(msg,inline=False,script=None):',Path('direction.py').read_text()+'\ndef _guidance(msg,inline=False,script=None):')
 mark='  mixed=not detail and not scene and mixed_history(msg,ids)'
 assert s.count(mark)==1
 s=s.replace(mark,r"""  if ('locale' in ids and chat_direction(msg,ids) and not re.search(r'\b(?:currenc\w+|exchange rates?|money|date formats?|time zones?|localized prices?|invoices?|payments?|locale switch\w*)\b',msg,re.I)):
   writing_ids=[i for i in ids if i!='locale']
   if not detail and not scene and writing_with_chat(msg,writing_ids):
    return field_guidance(msg,writing_ids,STAGE.split('Then, before finishing, load local interaction checks')[0])
"""+mark)
 data[n]=s.encode()
n='ux-instinct/references/continuity.md'
data[n]=data[n].replace(b'## Conversations\n',b'''## Conversations

For mixed-direction web chat, keep the app layout stable. Set dir=auto on the composer and each message body separately. Keep timestamps and sender names outside that body. Use unicode-bidi:plaintext on multiline bodies so each paragraph can choose direction. Preserve line breaks. Try an Arabic question followed by an English sentence on a new line. Check both punctuation marks after editing, switching rooms, sending and reopening. Also try an initial emoji and a Latin mention. Isolate generated mention chips. Preserve the user's literal text.
''')
if Path('test_direction.py').exists():data['test_direction.py']=Path('test_direction.py').read_bytes()
dest='UX-Instinct-v2.17.53-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for n,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(n),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
