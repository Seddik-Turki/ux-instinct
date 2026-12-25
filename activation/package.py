"""Build or install UX Instinct locally. No dependency on a global skill folder."""
from pathlib import Path
import sys,re,zipfile,json,shutil,argparse
HERE=Path(__file__).resolve().parent
NAME='build-web-interactions'
START='<!-- ux-instinct:begin -->'
END='<!-- ux-instinct:end -->'
def build():
 sys.path.insert(0,str(HERE.parent))
 import bundle
 old=bundle.build()
 desc='Build, fix or review interactive web UI behavior in JavaScript or frontend frameworks. Use for dashboard tables, search, filters, forms, bulk actions, media viewers, fullscreen controls and editors, including when another UI skill is active. Skip static pages, visual-only styling, backend work and prose.'
 doc=re.sub('name: ux-instinct\\ndescription: [^\\n]+','name: '+NAME+'\\ndescription: '+desc,old)
 assert doc!=old
 root=HERE/'package'/NAME
 (root/'agents').mkdir(parents=True,exist_ok=True)
 (root/'SKILL.md').write_bytes(doc.encode())
 (root/'agents/openai.yaml').write_bytes(b'''interface:
  display_name: "UX Instinct"
  short_description: "Build and check expected web interactions"
  default_prompt: "Use $build-web-interactions to implement and verify the expected behavior of this interface."
policy:
  allow_implicit_invocation: true
''')
 rules=START+"""
## Interactive web UI

When building or changing how people interact with a website, apply the relevant UX Instinct guidance below alongside existing design rules. Skip this section for static content, styling alone, documentation and back-end tasks. Honor explicit user requirements. These instructions are included here so they work even when the skill file is not opened separately.
"""+doc.split('# UX Instinct',1)[1].rstrip()+'\n'+END+'\n'
 (HERE/'package'/'project.md').write_bytes(rules.encode())
def install(dest,project=False):
 dest=Path(dest).resolve(strict=True)
 pkg=HERE/'package'
 target=dest/'.agents'/'skills'/NAME
 agent=dest/'AGENTS.md'
 if not dest.is_dir():raise ValueError('Expected an existing project folder')
 for path in (target,agent):
  if not path.resolve().is_relative_to(dest) or path.is_symlink():raise ValueError('Refusing redirected target')
 old=agent.read_bytes() if project and agent.exists() else b''
 if project:
  old.decode('utf-8')
  block=(pkg/'project.md').read_bytes()
  if START.encode() in old or END.encode() in old:
   if old.count(START.encode())!=1 or old.count(END.encode())!=1 or block not in old:raise ValueError('Existing section differs. Review it before installation.')
   add=False
  else:add=True
 if target.exists():
  for p in (pkg/NAME).rglob('*'):
   if p.is_file() and (target/p.relative_to(pkg/NAME)).read_bytes()!=p.read_bytes():raise ValueError('Existing skill differs. Review it before installation.')
 else:shutil.copytree(pkg/NAME,target)
 if project and add:
  with agent.open('ab') as stream:stream.write((b'\n\n' if old else b'')+block)
if __name__=='__main__':
 ap=argparse.ArgumentParser()
 ap.add_argument('--build',action='store_true')
 ap.add_argument('--install',type=Path)
 ap.add_argument('--project-rules',action='store_true',help='Append a marked block to project AGENTS.md')
 args=ap.parse_args()
 if args.build:build()
 if args.install:install(args.install,args.project_rules)
 if not args.install and not args.build:ap.print_help()
