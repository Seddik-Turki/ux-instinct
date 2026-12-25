from pathlib import Path
import json,hashlib,sys
sys.path.insert(0,'release')
from package import route
brief=Path('../research-167/brief.txt').read_text().strip()
hint=route.guidance(brief,True)
assert all(w in hint for w in ['keyboard moves','source-checked','without clicking','Queue once'])
Path('revised.txt').write_text(hint)
def count(n):
 rows=json.loads(Path(f'sort-{n}.json').read_text())
 return sum(x['active']==x['expected'] for x in rows)
assert count(168)==32
assert 'OK' in Path('unit.log').read_text()
Path('README.md').write_text(f"""# UX Instinct 2.17.33 candidate

The frozen Airshift prompt activated outbox, chat and sorting. Version 2.17.32 skipped focused editing guidance when sorting was also in scope. This candidate recognizes scripts used in production and handles a sortable list alongside prose and messaging. It suggests keyboard movement on handles, keeping item identities, drafts and focus. It also recognizes editing an article body in a chat workspace.

The Airshift hook returns {len(hint)} characters. Study 167 still uses the frozen 2.17.32 build. This is a routing evaluation. Application outcomes for the new version remain unmeasured.

## Checks

* {count(160)}/32 to {count(168)}/32 on the development matrix. Sixteen examples each run twice with different output requirements. These examples informed the change. A Linux host script false positive prompted removal of the ambiguous host qualifier.
* 124 unit tests passed. Temporary project install, automatic hook and removal passed for 13 briefs and 4 exclusions.
* Existing transfer checks passed 32/32 and gallery checks 24/24. The reserve set still scores 26/32. It misses object captions, observations and meeting minutes, each with two output variants.
* The prior routing groups are unchanged. See coverage.log. The new shortcut is a suggested convention for a focused handle. Check for existing bindings before using it.

Run build.py from here with the neighboring research folders intact. Run sort_matrix.py for the development comparison. The installable archive contains both copies of the router and the new test cases.

SHA-256 {hashlib.sha256(next(Path().glob('UX*.zip')).read_bytes()).hexdigest()}
""",encoding='utf8')
print(len(hint))
