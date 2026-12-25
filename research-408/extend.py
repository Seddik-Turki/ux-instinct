from pathlib import Path
p=Path('gallery_build.py')
s=p.read_text(encoding='utf8')
assert 'extraModes' not in s
s=s.replace('def pair(f):',"""from supplement import extraModes,extraSections,evidence
allm.update(extraModes)
sections.extend(extraSections)
def pair(f):""").replace("if 'values' in d:", """if m=='network':
     caption=('Online' if d['online'] else 'Offline')+f" · Gem 64 copies {d['copies']} · Draft {d['draft'] or 'empty'}"
    elif 'values' in d:""").replace("    else:caption='No recovery", """     if m=='button' and k=='after' and not r['offered']:caption+=' · No matching Undo button'
    else:caption='No recovery""")
p.write_text(s,encoding='utf8')
