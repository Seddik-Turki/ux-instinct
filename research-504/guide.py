from pathlib import Path
p=Path('../review-hub/index.html')
old=p.read_text(encoding='utf8')
assert '<input type="search"' in old and 'id="guide"' not in old
Path('hub-before.html').write_bytes(p.read_bytes())
s=old.replace('<input type="search"',Path('guide.html').read_text(encoding='utf8')+'<input type="search"',1).replace("for(const a of document.links)","document.querySelector('#guide').hidden=!!e.target.value.trim();for(const a of document.querySelectorAll('main a'))")
assert 'for(const a of document.links)' not in s
p.write_text(s,encoding='utf8')

