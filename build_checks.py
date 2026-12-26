"""Render the catalog as native disclosures. No build dependencies."""
import json
import re
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parent
demos = dict(voice='voice', chat='chat', feed='chat', checkout='cart', dialog='cart',
             media='orbit', manipulation='orbit', reentry='board', editor='board',
             edits='editor', undo='todo', navigation='grid', search='grid')
priority = dict(new=0, updated=1, existing=2)
entries = json.loads((root/'catalog.js').read_text(encoding='utf8').split('export const entries = ',1)[1])
assert len({e[0] for e in entries}) == len(entries) == 107, 'Review the count and release labels'
rows = []
for key,title,status,text,extra in sorted(entries,key=lambda e:(priority[e[2]],e[1].casefold())):
    assert re.fullmatch('[a-z]+',key)
    badge = '' if status=='existing' else f'<small class="{status}">{status.title()}</small>'
    link = f'<a href="./#{demos[key]}">Try the demo →</a>' if key in demos else ''
    second = f'<p>{escape(extra)}</p>' if extra else ''
    rows.append(f'<details id="{key}" data-status="{status}"><summary><span>{escape(title)}</span>{badge}</summary>'
                f'<div class="copy"><p>{escape(text)}</p>{second}'
                f'<div><code>python scripts/route.py checks {key}</code><a href="#{key}">Link to check</a>'
                f'{link}</div></div></details>')
page = root/'checks.html'
start = '<section aria-label="Interaction checks">'
before,rest = page.read_text(encoding='utf8').split(start)
_,after = rest.split('</section>',1)
page.write_bytes((before+start+'\n'+'\n'.join(rows)+'\n</section>'+after).encode())
