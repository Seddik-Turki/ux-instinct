"""Project-local hook setup. Review the command in Codex before use."""
import sys,os,json,hashlib,shutil,argparse,shlex
from pathlib import Path
HERE=Path(__file__).resolve().parent
FILES=['route.py','library.json']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def setup(project,remove=False,inline=False):
 root=Path(project).resolve(strict=True)
 cfg=root/'.codex'
 hooks=cfg/'hooks.json'
 dst=cfg/'ux-instinct'
 manifest=dst/'installation.json'
 if not root.is_dir():raise ValueError('Use a project directory')
 for p in [cfg,hooks,dst,manifest,*[dst/f for f in FILES]]:
  if p.is_symlink() or p.resolve()!=p or (p.is_file() and p.stat().st_nlink>1):raise ValueError('Refusing linked paths')
 raw=hooks.read_bytes() if hooks.exists() else None
 before=json.loads(raw.decode('utf-8-sig')) if raw is not None else {}
 obj=json.loads(json.dumps(before))
 handlers=obj.setdefault('hooks',{}).setdefault('UserPromptSubmit',[])
 if not isinstance(handlers,list):raise ValueError('Unexpected hook format')
 if manifest.exists():
  info=json.loads(manifest.read_text(encoding='utf8'))
  if handlers.count(info['item'])!=1 or any(sha(dst/f)!=info['files'][f] for f in FILES):raise ValueError('Installation changed. Review before updating.')
  if not remove:
   if any(sha(HERE/'package'/f)!=info['files'][f] for f in FILES):raise ValueError('Remove the prior release before updating')
   if info.get('inline',False)!=inline:raise ValueError('Remove the managed installation before changing guidance mode')
   return 'Already installed'
  handlers.remove(info['item'])
  if not handlers and not info['had_event']:del obj['hooks']['UserPromptSubmit']
  if not obj['hooks'] and not info['had_hooks']:del obj['hooks']
  if obj or info['had_file']:hooks.write_text(json.dumps(obj,indent=2)+'\n',encoding='utf8')
  else:hooks.unlink()
  for p in [manifest,*[dst/f for f in FILES]]:p.unlink()
  if not any(dst.iterdir()):dst.rmdir()
  return 'Removed'
 if remove:return 'No managed installation found'
 if dst.exists() or 'ux-instinct' in json.dumps(handlers):raise ValueError('Conflicting configuration')
 guide=root/'AGENTS.md'
 if guide.exists() and b'ux-instinct:begin' in guide.read_bytes():raise ValueError('Remove prior UX Instinct rules with their original installer first.')
 cmd=[sys.executable,str(dst/'route.py')]
 if os.name=='nt' and any(c in ''.join(cmd) for c in '%!$"\r\n'+chr(96)):raise ValueError('Use plain paths without shell expansion characters')
 command=' '.join('"'+v+'"' for v in cmd) if os.name=='nt' else shlex.join(cmd)
 if inline:command+=' hook-inline'
 item={'hooks':[{'type':'command','command':command,'timeout':5}]}
 info=dict(inline=inline,had_event='UserPromptSubmit' in before.get('hooks',{}),had_hooks='hooks' in before,had_file=raw is not None,item=item,files={f:sha(HERE/'package'/f) for f in FILES})
 handlers.append(item)
 dst.mkdir(parents=True)
 tmp=dst/'pending.json'
 try:
  for f in FILES:shutil.copyfile(HERE/'package'/f,dst/f)
  manifest.write_text(json.dumps(info,indent=2),encoding='utf8')
  if (hooks.read_bytes() if hooks.exists() else None)!=raw:raise ValueError('Hook file changed during setup')
  tmp.write_text(json.dumps(obj,indent=2)+'\n',encoding='utf8')
  tmp.replace(hooks)
 except Exception:
  for f in [manifest,*[dst/f for f in FILES],tmp]:f.unlink(missing_ok=True)
  dst.rmdir()
  raise
 return 'Hook added. Review the project and command in Codex /hooks before use.'
if __name__=='__main__':
 cli=argparse.ArgumentParser()
 cli.add_argument('project')
 options=cli.add_mutually_exclusive_group()
 options.add_argument('--inline',action='store_true')
 options.add_argument('--remove',action='store_true')
 args=cli.parse_args()
 try:print(setup(args.project,args.remove,args.inline))
 except (ValueError,OSError,AttributeError) as e:cli.error(str(e))
