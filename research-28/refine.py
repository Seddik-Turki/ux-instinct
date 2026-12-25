from pathlib import Path
p=Path(__file__).with_name('upgrade.py')
s=p.read_text(encoding='utf8')
s=s.replace("new=list(requests)",r"""index['correction']['pattern']+=r'|(?:take back|change|amend) (?:a |the |my |their )?(?:last |sent |previous |chat )?message|(?:fix|correct) (?:a |my |the )?(?:typo|mistake) in (?:a |the |my |their )?(?:sent |chat )?message'
index['forwarding']['pattern']+=r'|(?:send|share) (?:a )?copy of (?:a |the |this )?message'
index['outbox']['pattern']+=r'|(?:chat |same )?messages? (?:appears?|arrives?|shows? up|sends?) twice|(?:chat|messenger|messaging) (?:that )?(?:works? |while )?offline'
index['reviewedits']['pattern']+=r'|propos(?:e|ed|ing) (?:edits?|changes) to (?:the )?(?:text|paragraphs?|manuscript|document)'
index['versions']['pattern']+=r'|overwrit(?:es?|ing) (?:my |their |the )?(?:changes|edits|work) (?:from|in|by|made)'
index['reentry']['pattern']+=r'|keep (?:my|your|their|the) place in (?:the |a )?(?:form|application|document|wizard|checkout)|(?:finish|complete|resume) (?:it |the form )?later'
index['picking']['pattern']+=r'|(?:choose|clicking|choosing) (?:on )?(?:a |the |an )?(?:part|object|component|mesh)'
index['framing']['pattern']+=r'|exploded (?:views|assemblies|diagrams)'
new=list(requests)""")
s=s.replace('for folder in [',r'''s=s.replace(" if not intent(text)",r""" if has(r'(?:unit|integration|snapshot) tests?',text) and not has(r'and (?:build|fix|implement) (?:the )?(?:app|ui|component)',text):return [],'',False,[]
 if not intent(text)""")
s=s.replace("typos?|tracing",r"typos?(?! in (?:a |the |my |their )?(?:sent |chat )?message\b)|tracing")
s=s.replace("  if ms:hits.append",r"""  if e['id'] in {'framing','picking','correction','outbox','forwarding','reentry','reviewedits','versions'}:
   ms=[m for m in ms if not re.search(r'\b(?:without|omit|skip|exclude|no) (?:an? |the |any )?(?:[\w-]+ ){1,4}(?:or|and) (?:an? |the |any )?$',text[:m.start()])]
  if e['id']=='reviewedits' and has(r'music|playlist|shuffle|analytics pipeline|tracking pixel',text):continue
  if e['id']=='outbox' and has(r'delivery (?:costs?|pricing|fees?)',text):continue
  if e['id']=='reentry':
   ms=[m for m in ms if not re.match(r'(?:after|across|on) |(?:finish|complete|resume) .*later',m[0]) or has(r'drafts?|sessions?|editors?|checkout|progress|forms?|applications?|wizard|work|unsaved|input|lost|loses?|disappear\w*|unfinished|resume|place|survey|questionnaire|documents?|editing|step',text)]
  if ms:hits.append""")
for folder in [''')
p.write_text(s,encoding='utf8')
