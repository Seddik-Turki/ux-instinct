from pathlib import Path
other=Path('../research-362')
s=(other/'handoff_gallery.py').read_text(encoding='utf8')
s=s[:s.index('steps=')]+"""steps={'typed':'Edit prose and start a message','delivered':'Send in the linked tab','returned':'Go back to the first tab','undo':'Undo in chat','redo':'Redo in chat','later':'Start the next draft','fresh':'Reopen from storage'}
"""+s[s.index('def describe'):]
s=s.replace('362','366').replace('Two tabs','Send and undo').replace('across tabs','after sending').replace("d['shared']['text']=='Ceramic 248' and d['sent']","d['typed']['chat']=='Amber 536' and d['delivered']").replace("d[k]['text']","d[k]['chat']").replace("d[k]['prose']","d[k]['note']")
s=s[:s.index('Start a chat draft')]+"""Edit the manuscript and type a chat draft. Use Link tab and send there. Back in the original chat, undo and redo. Does a sent draft come back?"""+s[s.index("'+s[b+1:]"):]
Path('remote_gallery.py').write_text(s,encoding='utf8')
for name in ['steps_test.py','ballot_test.py','live_tab.py','allFull.py']:
 s=(other/name).read_text(encoding='utf8').replace('362','366').replace('handoff_gallery','remote_gallery').replace("'shared'","'typed'").replace("'sent'","'delivered'")
 Path(name).write_text(s,encoding='utf8')
