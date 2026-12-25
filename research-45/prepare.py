from pathlib import Path
import json
old=Path('../research-44')
s=(old/'build.py').read_text().replace('research-42','research-44').replace('2.13.3','2.13.4').replace('2.13.2','2.13.3').replace('b9db0271308d9541f82e02dfefdcb2ad4dbc61c40e8156c885e9ff1b6f538014','306384f4fcad7579eba88ff7e72d4b41d6dbbad263b80262a1f186c6aa7a9bef')
s=s[:s.index(' route_text=route_text.replace')]+""" a1=route_text.index(" editorial=r'")
 a2=route_text.index("def plan(",a1)
 route_text=route_text[:a1]+more+chr(10)+(root/'constant.txt').read_text()+route_text[a2:]
 route_text=route_text.replace("|article|tutorial|report|essay(?! editor","|article(?! editor"+chr(92)+"b)|tutorial|report|essay(?! editor")
 route_text=route_text.replace("|draft|update|create|generate|edit|add) (?:an? |the |some )?", "|draft|update|create|generate|edit|add) (?:an? |the |some )?(?:draft )?")
 route_text=route_text.replace(" contextual(text,scene,include)"+chr(10)," contextual(text,scene,include)"+chr(10)+(root/'filter.txt').read_text(encoding='utf8')+chr(10))
"""+s[s.index(' path.write_text'):]
s=s.replace('class ProposalRouting','class BoundaryRouting')
Path('build.py').write_text(s)
Path('cases.json').write_bytes((old/'unseen.json').read_bytes())
