from pathlib import Path
p=Path('build.py')
s=p.read_text(encoding='utf8').replace("pos=text.index",r'''snippet+=(root/'concepts.txt').read_text(encoding='utf8')
text=text.replace("return bool(has(r'delete|",r"return bool(has(r'save (?:my |the |our )?(?:form|answers|progress)|zoom|center|centre|focus on|help me (?:find|search|look up)|delete|")
text=text.replace('noninteractive|static ',r'noninteractive|(?:still|static) (?:web |display |banner )?ad(?:vertisement)?|static ')
text=text.replace(".lower().replace(", """.lower().replace('’',"'").replace(""")
text=text.replace(' hits=[]',r""" if has(r'model',text) and has(r'inspect\w*|assembly|rendered',text) and has(r'parts?|pieces?|components?',text) and has(r'click|tap|pick|select',text):
  scene=True
 hits=[]""",1)
pos=text.index''')
s=s.replace("files['test_phrasing.py']",'''cases.extend([['!manipulation','Move and rotate the camera around the selected object in a 3D viewer.'],['!edits','Show the saved answers in a questionnaire.'],['!findmessage','Make a chat panel to find a member by username.'],['!editor','Build an online library to read novels.'],['!outbox','Build chat with an offline presence indicator.'],['!framing','Make a 3D app with zoom on the whole scene.'],['!chat','Make a static banner ad for a messenger.'],['editor','Create a tool to compose a book.'],['edits','Save my answers as I work.'],['manipulation','Build a 3D studio to position and spin objects.']])
files['test_phrasing.py']''')
p.write_text(s,encoding='utf8')
