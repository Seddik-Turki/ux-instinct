from pathlib import Path
p=Path('frames.py')
a=['<iframe class="editor" id="briefFrame" title="Editable design brief" src="about:blank"></iframe>','<iframe class="editor" id="chatFrame" title="Message to Leo" src="about:blank"></iframe>']
assert all(Path('outputs/show2-astra-nudge.html').read_text(encoding='utf8').count(s)==1 for s in a)
p.write_text(p.read_text().replace('allowed=[]','allowed='+repr(a)))
