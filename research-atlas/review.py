import json
from pathlib import Path
updates={
'access-16':('0:27','A person uses a mouth stick at a laptop keyboard.'),
'access-17':('0:26–0:33','A generic orange error banner is followed by a date-format instruction above the populated form.'),
'access-20':('0:30','The checkout shows a Change action near the shipping details and Place Order above the summary.'),
'commerce-20':('0:54–1:05','A partial basketball query has three completions with the same prefix and different endings. The preceding slide suggests distinguishing the appended characters.'),
'commerce-25':('0:34–0:49','Arrows point to Save & Continue on a card form and Place Your Order on a separate review screen.'),
'commerce-27':('0:24–0:31','The title slide recommends making guest checkout the most prominent option. This sample does not establish an effect size.')}
for name in ['access','workflows','interaction','commerce']:
 p=Path(name+'.json')
 a=json.loads(p.read_text(encoding='utf-8-sig'))
 for i,r in enumerate(a):
  ref=name+'-'+str(i)
  if ref in ('workflows-4','workflows-15'):r['locator']='Steps 1–5'
  if name=='access' and 'https://' in r['locator']:
   loc,url=r['locator'].split('https://',1)
   r.update(companion='https://'+url,locator=loc.rstrip(' •'))
  if ref in updates and r['level']!='frame':
   t,o=updates[ref]
   r.update(level='frame',locator=t+' · '+('plus WAI script' if name=='access' else 'plus video description'),observation=o+' '+r['observation'])
  if ref=='interaction-47':r.update(test='In two viewers where F is free, focus the second and toggle it. Verify no toggle from a nested annotation input, an editable descendant or outside both viewers.')
  if ref=='interaction-40':r['title']='Userlist’s thoughtful empty state screen ft. Jane Portman | Behind The Experience Ep. 18'
  if ref=='interaction-43':r['title']='The Perfect Empty State ft. Yaakov Carno'
 if name=='interaction' and len(a)==49:a.pop()
 p.write_text(json.dumps(a,ensure_ascii=False,indent=1),encoding='utf8')

