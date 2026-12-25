"""Count alternate error locations and confirmation prompts separately."""
import json,glob,collections,re
from pathlib import Path
rows=collections.defaultdict(list)
for p in sorted(Path('scores/dashboard').glob('*.json')):
 r=json.loads(p.read_text());a=json.loads((Path('audit')/p.name).read_text())
 b=a['reject'];d=a['draft']
 assert 'error' not in b and 'error' not in d
 ok=all(r['pairs']['recovery'])
 alt=not ok and r['pairs']['recovery'][1] and b['retained'] and b['enabled'] and not b['writes'] and bool(re.search('could|fail|retry|try again|unable',b['text'],re.I))
 rows[p.stem.split('-')[0]].append((sum(map(all,r['pairs'].values())),int(alt),int(bool(d['dialogs']) and d['stayed'] and d['value']=='one')))
 if alt:print('Alternate visible feedback',p.name)
assert len(rows)==8 and all(len(v)==5 for v in rows.values())
out=['# Supplementary replay','','Every dashboard was replayed for rejected saves and interrupted edits. Credit a missed recovery pair when a retry actually worked in the frozen test, no failed write committed, the field retained its value, saving stayed enabled and the detail surface contained visible error or retry wording. The second column of counts identifies prompts that kept the draft on screen when dismissed. Those are reported separately, with no added credit.','','| Arm | Additional recovery passes | Protected via prompt | Revised pairs | Revised % |','|---|---|---|---|---|']
for arm,v in rows.items():
 score,add,protect=map(sum,zip(*v))
 out.append(f'| {arm} | {add} | {protect} | {score+add}/45 | {(score+add)/45:.1%} |')
Path('REPLAY.md').write_text('\n'.join(out)+'\n',encoding='utf8')
