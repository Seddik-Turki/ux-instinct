from pathlib import Path
old=Path('../research-159/build.py').read_text()
code=old[:old.index('anchor=" if has')].replace('research-156','research-159')+r'''
a=src.index(' text=re.sub(',src.index('# Artwork requested inside'))
b=src.index('\n',a)
src=src[:a]+r""" # Distinguish a requested illustration from artwork inside a working app.
 if has(r'(?:create|build|generate|make|design|draw|render) (?:an? |the )?(?:[\w-]+ ){0,3}illustration of',text):return False
 text=re.sub(r'\b(?:include|add|show|display|has|have|give each [\w-]+) (?:an? |the )?(?:[\w-]+ ){0,3}illustration of (?:each|its|the|a|an) (?!(?:[\w-]+ ){0,3}(?:editor|app|screen|dialog|interface|dashboard|chat|workspace|site|page|form|window)\b)(?:[\w-]+ ){0,2}[\w-]+(?=[.,;!]|$| (?:on|in|for|with|per|beside|alongside)\b)','include artwork',text)""" + src[b:]
patch('review text|descriptions?', 'review text|(?:field|fitting|production|release|case) notes|descriptions?')
'''+old[old.index("for n in ['package/route.py'"):].replace('2.17.31','2.17.32').replace('2.17.30','2.17.31')
code=code.replace('dest=', "data['test_artwork_routing.py']=Path('routing_tests.txt').read_bytes()\ndest=",1)
Path('build.py').write_text(code)
p=Path('coverage.py')
p.write_text(p.read_text().replace('[156,159]','[159,160]'))
p=Path('../research-158/generalize.py')
Path('generalize.py').write_text(p.read_text().replace('[156,159]','[159,160]').replace('for n in [159,160]:',"""briefs.extend([('create illustration','Create an illustration of the product where people edit notes and chat with clients.'),('build illustration','Build an illustration of a product where people edit articles and chat with clients.')])
for n in [159,160]:"""))


