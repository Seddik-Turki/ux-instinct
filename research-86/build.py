from pathlib import Path
import zipfile,hashlib
base=Path('../research-81/UX-Instinct-v2.16.5-preview.zip')
assert hashlib.sha256(base.read_bytes()).hexdigest()=='ab1f0c3e176894b14d1798fe42420acdccdbd6e49065ea133cc7ebbe846e4779'
with zipfile.ZipFile(base) as z:d={n:z.read(n) for n in z.namelist()}
def change(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
r=Path('../research-84/candidate/route.py').read_bytes()
assert r==d['package/route.py'].replace(b'(?:only )?backend',b'(?:(?:only|simulated|mock|local|in-browser) ){0,2}backend')
r=change(r.decode(),'def hook(msg):\n text=deferred(msg)',"""def guidance(msg,inline=False,script=None):
 if inline:
  ids,_,scene,detail=plan(msg)
  if not ids:return ''
  tested=({'versions','editor','edits'},{'chat','outbox'},{'manipulation','media'})
  if not detail and set(ids) in tested and ('media' not in ids or scene):
   stage=STAGE.split('Then, before finishing, load local interaction checks')[0]
   return (stage+'Then, before finishing, apply this when relevant. '+fallback(ids)
           +' Keep the focal point, hierarchy and usable alternatives intact.')
 return deferred(msg,script)

def hook(msg,inline=False):
 text=guidance(msg,inline)""")
for a,b in [('prepare(msg):','prepare(msg,inline=False):'),('extra=deferred(msg,str','extra=guidance(msg,inline,str'),("if mode=='hook':","if mode in ('hook','hook-inline'):"),("out=hook(payload.get('prompt',''))","out=hook(payload.get('prompt',''),mode=='hook-inline')"),("elif mode=='exec':","elif mode=='inline':\n  print(guidance(sys.stdin.read(),True))\n elif mode in ('exec','exec-inline'):"),('input=prepare(msg)','input=prepare(msg,mode=="exec-inline")'),('hook, checks, preview or exec','hook, hook-inline, checks, preview, inline, exec or exec-inline')]:r=change(r,a,b)
for n in ['package/','ux-instinct/scripts/']:
 assert d[n+'route.py']==d['package/route.py'] or n=='ux-instinct/scripts/'
 d[n+'route.py']=r.encode()
s=d['install.py'].decode()
for a,b in [('setup(project,remove=False)','setup(project,remove=False,inline=False)'),("   return 'Already installed'", """   if info.get('inline',False)!=inline:raise ValueError('Remove the managed installation before changing guidance mode')
   return 'Already installed'"""),(" item={'hooks'", " if inline:command+=' hook-inline'\n item={'hooks'"),('info=dict(had_event','info=dict(inline=inline,had_event'),(" cli.add_argument('--remove'", " options=cli.add_mutually_exclusive_group()\n options.add_argument('--inline',action='store_true')\n options.add_argument('--remove'"),('setup(args.project,args.remove)','setup(args.project,args.remove,args.inline)')]:s=change(s,a,b)
d['install.py']=s.encode()
for file in ('README.md','INSTALL.md'):
 s=d[file].decode().split('\n',1)[1]
 d[file]=("""# UX Instinct · 2.17.0 preview

## Optional shorter guidance

Use python install.py PROJECT --inline for the project hook, or pipe one brief to python package/route.py inline to inspect the guidance offline. The exec-inline adapter passes it to Codex. Use only one delivery method. Remove an existing managed hook with its installer and --remove before switching. Review the command in /hooks.

Default delivery still requests detailed checks. With --inline, three exact combinations get one design-first reminder instead. These cover editor + edits + versions, chat + outbox, and 3D manipulation + media. Thread and attachment detail requests retain the detailed path. Unmatched prompts receive nothing. Portable discovery stays unchanged. Shorter guidance can omit checks. Inspect the output for your task.
"""+s).encode()
d['test_inline.py']=Path('test_inline.py').read_bytes()
with zipfile.ZipFile('UX-Instinct-v2.17.0-preview.zip','w') as z:
 for n,b in sorted(d.items()):z.writestr(zipfile.ZipInfo(n),b,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile('UX-Instinct-v2.17.0-preview.zip') as z:z.extractall('release')

