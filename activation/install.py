"""Install UX Instinct in one project. Run with Python 3.10 or later."""
import argparse,hashlib,json
from pathlib import Path
import package
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def paths(root):
 base=root/'.agents'/'skills'/package.NAME
 return base,root/'AGENTS.md',base/'.ux-instinct-install.json'
def safe(root,p):
 if p.is_symlink() or not p.resolve().is_relative_to(root):raise ValueError(f'Unexpected link {p}')
def deploy(root,managed=True):
 root=Path(root).resolve(strict=True)
 base,agent,manifest=paths(root)
 for path in (base,manifest,agent,base/'SKILL.md',base/'agents'/'openai.yaml'):safe(root,path)
 if manifest.exists():
  data=json.loads(manifest.read_text(encoding='utf8'))
  if data['managed']!=managed:raise ValueError('Remove the earlier installation before switching mode.')
  if data['files']!=[digest(base/'SKILL.md'),digest(base/'agents'/'openai.yaml')]:raise ValueError('Installed files were edited.')
  if managed and (package.HERE/'package'/'project.md').read_bytes() not in agent.read_bytes():raise ValueError('Project instructions changed.')
  return 'Already installed'
 if base.exists():raise ValueError(f'Existing skill at {base}. Review it before installing.')
 if (base.parent/'ux-instinct').exists():raise ValueError('An earlier ux-instinct skill exists. Move it outside the skills directory before installing this edition.')
 existed=agent.exists()
 old=agent.read_bytes() if managed and existed else b''
 if package.START.encode() in old or package.END.encode() in old:raise ValueError('A project block is already present.')
 if managed and len(old)+(package.HERE/'package'/'project.md').stat().st_size+2>32000:raise ValueError('Large project guidance. Review and integrate project.md manually, or use --skill-only.')
 package.install(root,managed)
 data=dict(managed=managed,existed=existed,separator=bool(old),files=[digest(base/'SKILL.md'),digest(base/'agents'/'openai.yaml')])
 manifest.write_text(json.dumps(data,indent=2),encoding='utf8')
 return 'Installed in '+str(root)
def remove(root):
 root=Path(root).resolve(strict=True)
 base,agent,manifest=paths(root)
 paths_=[base/'SKILL.md',base/'agents'/'openai.yaml']
 for p in [base,agent,manifest,*paths_]:safe(root,p)
 data=json.loads(manifest.read_text(encoding='utf8'))
 if data['files']!=list(map(digest,paths_)):raise ValueError('Skill files changed. Preserve edits before removing.')
 if data['managed']:
  raw=agent.read_bytes()
  block=(b'\n\n' if data['separator'] else b'')+(package.HERE/'package'/'project.md').read_bytes()
  if raw.count(block)!=1:raise ValueError('Project guidance changed. Preserve edits before removing.')
  rest=raw.replace(block,b'',1)
  if rest or data['existed']:agent.write_bytes(rest)
  else:agent.unlink()
 for p in [*paths_,manifest]:p.unlink()
 for folder in [base/'agents',base]:
  if not any(folder.iterdir()):folder.rmdir()
 return 'Removed from '+str(root)
if __name__=='__main__':
 cli=argparse.ArgumentParser(description='Project-local UX Instinct. By default adds the skill and a marked, removable section in AGENTS.md.')
 cli.add_argument('project',type=Path)
 group=cli.add_mutually_exclusive_group()
 group.add_argument('--skill-only',action='store_true')
 group.add_argument('--remove',action='store_true')
 opts=cli.parse_args()
 try:print(remove(opts.project) if opts.remove else deploy(opts.project,not opts.skill_only))
 except (OSError,ValueError) as e:cli.error(str(e))
