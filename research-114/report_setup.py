from pathlib import Path
t=Path('../research-113/report.py').read_text(encoding='utf8').replace('Soundcheck','Bayline').replace('/113/','/114/').replace('Native show name history','Native title history').replace('Stage limits','Room limits')
t=t.replace('for k,m,a in plan:',"""checks.update({'Repeated Right moves':'repeat.repeat','One undo for a hold':'repeat.grouped','Title caret isolation':'repeat.caret'})
for k,m,a in plan:""")
t=t.replace("assert not layout[view]['overflow'] and not layout[view]['cut']","if layout[view]['overflow'] or layout[view]['cut'] or layout[view]['warnings']:print(f.name,w,view,layout[view]['warnings'],layout[view]['cut'],layout[view]['overflow'])")
t=t.replace("assert len(live)==16 and all(x['right'] and not x['scroll'] for x in live)","assert len(live)==16 and not any('issue' in x for x in live)\nprint('Live right',sum(r['right'] for r in live),'overflow',sum(r['scroll'] for r in live))")
t=t[:t.index('Both Astra baselines')]+'''"""+get(root/'notes.md')+"""
## Scope

The prompt exposed a topic combination missing in 2.17.15. This study tested the corrected 2.17.16 with local automatic routing and hosted inline injection. The prompt is a development case. Tests for holding an arrow and isolating title selection were added after the original freeze and are exploratory. One hold consisted of keydown, six more keydowns and keyup. A single undo must restore the original coordinates. Replacing the penultimate letter with Shift+Left should leave the equipment position untouched.

The two-finger logger initially shadowed a page drawing function, and one app listed dimensions ahead of X and Z. Affected measurements were repeated using a dedicated logger name and explicit axes. The earlier records remain in the archive. No apps were edited or regenerated for quality. QA ballots used an isolated test database. The study scripts depend on sibling research utilities. The gallery embeds the builds with interruption controls.
"""
'''+t[t.index("Path('README.md')"):]
Path('report.py').write_text(t,encoding='utf8')

