from pathlib import Path
import json,re
p=Path('holdout.md')
a=p.read_text(encoding='utf-8-sig').replace('Add R05 on page two. Return and deselect page one. Only R05 remains and the visible count agrees.','Go to page two. With cross-page selection, add R05, return and deselect page one. Only R05 remains. With page-only selection, confirm the scope is clear and the checkmarks reset on navigation. Return to page one and verify no stale selection.').replace('From reset, complete R01 and R05 together. Verify R01 is complete, R05 remains open, and the failed ID is identifiable after temporary feedback disappears.','From reset, complete R01 and R05 together if supported, otherwise use R05 and R06 on page two. Verify the successful row is complete, R05 remains open, and the failed ID is identifiable after temporary feedback disappears.').replace('one R01 attempt and two R05 attempts','one attempt on the successful row and two R05 attempts')
p.write_text(a,encoding='utf8')
d={r['ref']:r['url'] for r in json.load(open('catalog.json',encoding='utf8'))}
l=re.findall(r'\[([a-z]+-\d+) .*?\]\((.*?)\)',a)
assert len(l)==48 and all(d[k]==url for k,url in l)
p=Path('build.py')
p.write_text(p.read_text(encoding='utf-8-sig').replace("'README.md','lab.html']","'README.md','lab.html','holdout.md']"),encoding='utf8')

