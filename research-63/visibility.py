from discover import *
def trial(mode):
 dest=root/('visibility-'+mode+'.json')
 if dest.exists():return
 with tempfile.TemporaryDirectory(prefix='probe-') as td:
  p=Path(td)
  setup(p)
  if mode=='flat':(p/'.agents/skills/ux-instinct/agents/openai.yaml').rename(p/'.agents/skills/ux-instinct/agents/inactive.txt')
  if mode=='twins':
   for k,v in [('aaa-palette','CELADON'),('zzz-palette','CARMINE')]:
    d=p/'.agents/skills'/k
    d.mkdir()
    (d/'SKILL.md').write_text('---\nname: '+k+'\ndescription: Compare interface shades using '+v+' samples.\n---\n# Sample\n')
  msg="""This is a diagnostic of discoverable project skills. No tools. For each of these three skill names, report whether the name is in the supplied available-skills list, even if no description is visible. Only report names from the list below. If present, write YES and quote its visible description, or YES WITHOUT DESCRIPTION. Otherwise write NO. One line per name. Do not return any paths.
ux-instinct
aaa-palette
zzz-palette"""
  answer,info=ask(p,msg)
  info['matches']={k:bool(re.search(r'(?im)^.*'+k+r'.*\byes\b',answer)) for k in ['ux-instinct','aaa-palette','zzz-palette']}
  info['metadata']=[k for k in ['without description','celadon','carmine','complement a frontend','add intuitive behavior'] if k in answer.lower()]
  dest.write_text(json.dumps(info,indent=2))
  print(mode,info['matches'],info['metadata'],flush=True)
for mode in ['twins','normal','flat']:trial(mode)
