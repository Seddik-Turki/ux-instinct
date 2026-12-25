"""Install one tested rule block in a project's AGENTS.md. No model or network."""
import argparse, pathlib, os
from pathlib import Path
HERE=Path(__file__).resolve().parent
start=b'<!-- ux-instinct:begin -->'
end=b'<!-- ux-instinct:end -->'
def apply(project,mode):
 root=Path(project).resolve(strict=True)
 if not root.is_dir():raise ValueError('Select an existing project directory.')
 file=root/'AGENTS.md'
 if file.is_symlink() or (file.exists() and (not file.is_file() or file.stat().st_nlink>1)):
  raise ValueError('Expected an ordinary, unlinked AGENTS.md.')
 old=file.read_bytes() if file.exists() else b''
 old.decode('utf8')
 blocks={k:(HERE/(k+'.md')).read_bytes() for k in ['lean','micro']}
 if mode!='remove' and any((root/'.agents/skills'/name).exists() for name in ['ux-instinct','build-web-interactions']):
  raise ValueError('Previous local skill detected. Use its original uninstaller before switching versions.')
 if start in old or end in old:
  if old.count(start)!=1 or old.count(end)!=1:raise ValueError('Ambiguous managed section.')
  i=old.index(start);j=old.index(end)+len(end)
  part=old[i:j].replace(b'\r\n',b'\n')
  if part not in [v.replace(b'\r\n',b'\n').strip() for v in blocks.values()]:
   raise ValueError('Original or edited guidance present. Review before changing it.')
  if mode=='remove':
   if old[j:].startswith(b'\r\n'):j+=2
   elif old[j:].startswith(b'\n'):j+=1
   new=old[:i]+old[j:]
  else:new=old[:i]+blocks[mode].rstrip()+old[j:]
 elif mode=='remove':return 'No compact block present'
 else:
  if old and not old.endswith(b'\n'):oldsep=b'\n'
  else:oldsep=b''
  new=old+oldsep+blocks[mode]
 if mode!='remove' and len(new)>32000:raise ValueError('Review large instruction file before installing.')
 if new==old:return 'Already installed'
 if (file.read_bytes() if file.exists() else b'')!=old:raise ValueError('File changed while preparing the installation.')
 file.write_bytes(new)
 return 'Updated '+str(file)
if __name__=='__main__':
 ap=argparse.ArgumentParser(description='Manage one automatic UX Instinct project block.')
 ap.add_argument('project',type=Path)
 ap.add_argument('--mode',choices=['micro','lean','remove'])
 args=ap.parse_args()
 try:
  import json
  mode=args.mode or json.loads((HERE/'choice.json').read_text())['choice']
  if mode=='full':ap.error('Neither compact version met all criteria. Use the full installer, or specify a compact mode for evaluation.')
  print(apply(args.project,mode))
 except (ValueError,OSError) as e:ap.error(str(e))
