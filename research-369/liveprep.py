from pathlib import Path
s=Path('../research-365/live_tab.py').read_text().replace('from workflow import *','from repair import *').replace("+'365'+","+'369'+").replace('range(4)','range(1)').replace("p.evaluate('records[index].id.slice(8)')",repr('show2-sol'))
s=s.replace('with sync_playwright()',"""cfg['show2-sol-control']=dict(note='#notes',chat='#message',send='#composer button',log='#thread',noteTab='#notes-tab',chatTab='#chat-tab')
with sync_playwright()""")
Path('live.py').write_text(s)
