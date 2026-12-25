from pathlib import Path
p=Path('examples.py')
s=p.read_text().replace("cases=[","""cases=[
 ("Build a translator directory with translator suggestions",[],["reviewedits"]),
 ("Build a 3D viewer with a parts tree but no picking",[],["picking"]),
 ("Show a report for saved applications in a registration dashboard",[],["reentry"]),
 ("Add accept and reject controls to proposed corrections in a document",["reviewedits"],[]),
 ("Build a CAD browser with linked parts tree",["selectiontree","picking"],[]),
 ("Create a translation editor without reviewer suggestions",[],["suggestions","reviewedits"]),
 ("Build a 3D viewer with a parts tree without an assembly tree",["selectiontree","picking"],[]),
 ("Make a translator directory with search suggestions",["suggestions"],["reviewedits"]),""")
if 'translator directory' not in p.read_text():p.write_text(s)
p=Path('build.py')
s=p.read_text().replace("translat(?:ions?|ors?)","translations?|translator(?:.s|s.)? desk").replace("applications? (?:process|wizard)|registration',text)","applications? (?:process|wizard)|registration wizard',text)")
s=s.replace(' if scene and requested',""" if requested(r'proposed corrections?') and has(r'document|writing|manuscript|passage|text|editors?',text) and has(r'accept|reject',text):
  include('reviewedits')
 if scene and requested""")
s=s.replace("for folder in ['package'",r'''route=route.replace('cad (?:viewer|viewport|workspace|assembly)',r'cad (?:viewer|viewport|workspace|assembly|browser with (?:linked )?parts tree)')
route=route.replace(" if 'snapshots' in active:",r""" if scene and has(r'(?:no|without|disable|omit|exclude) (?:object |part )?picking',text):
  hits=[h for h in hits if h[3]!='picking']
 if has(r'(?:no|without|omit|exclude) (?:reviewer|translator|editorial) suggestions?',text) and not has(r'autocomplete|typeahead|combobox|(?:search|query|address|recipient|mention) suggestions?',text):
  hits=[h for h in hits if h[3]!='suggestions']
 if 'snapshots' in active:""")
for folder in ['package' ''')
p.write_text(s)
