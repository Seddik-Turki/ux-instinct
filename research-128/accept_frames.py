from pathlib import Path
import re
f=Path('outputs/show1-astra-nudge.html')
tags=re.findall(r'<iframe [^>]+></iframe>',f.read_text(encoding='utf8'))
assert len(tags)==2 and all(re.fullmatch(r'<iframe class="(chat|notes)-frame" title="\$\{j.title\} (production notes|proof message composer)"></iframe>',t) for t in tags)
s=Path('../research-126/frames.py').read_text(encoding='utf8')
s=s[:s.index(' allowed=')]+' allowed='+repr(tags)+s[s.index('\n for i,tag'):]
Path('frames.py').write_text(s,encoding='utf8')
p=Path('common.py')
if 'import frames' not in p.read_text():p.write_text(p.read_text().replace('def matches(f):','import frames\ndef matches(f):'))
