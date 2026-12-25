from pathlib import Path as P
import json,shutil,zipfile
base=P('../instinct2/release')
out=P('release')
def original(f):return (base/f).read_text(encoding='utf8')
cards=[
('booking',r'booking (?:form|flow|page|widget|app|site|system)|(?:restaurant|hotel|table|appointment|flight|ticket|room) (?:booking|reservations?)|(?:book|reserve) (?:a |an )?(?:table|room|appointment|flight)|availability search|reservation (?:form|flow|widget|page)',
'Offer editable, low-risk defaults. Keep alternatives reachable and preserve manual choices. Put verified availability by Search. On change, clear stale counts, ignore older replies and distinguish checking, none and failed. Suggest another time without silently booking it.',
'Build a restaurant reservation page for groups.'),
('purchase',r'product (?:details?|pages?|variants?|configurator)|add.to.cart|unit pric(?:e|ing)|quantity (?:selector|stepper)|sold by weight|pack sizes?|grocery (?:app|store)',
'Group variant, unit price and quantity with the purchase action. Show the current line subtotal beside it or in its label. Derive presets, custom amounts and cart from one price calculation. Disable unavailable combinations. Keep paid extras opt-in.',
'Build a grocery store with fruit sold by weight.'),
('onboarding',r'onboarding|first[- ](?:run|use|visit)|getting started (?:flow|checklist)|welcome (?:flow|wizard)|profile (?:completion|setup)|guest (?:preview|mode)|setup checklist',
'Make the first useful task obvious. Where permissions allow, let people try a real example before registration. Preserve work through sign-in and return to it. Separate optional setup. Count only completed work and let people resume without repeating it.',
'Build an onboarding flow for a portfolio maker.'),
('goals',r'habit (?:tracker|tracking|app)|streaks?|gamif(?:y|ied|ication)|daily goals?|weekly goals?|goal track(?:er|ing)|learning progress|workout tracker|activity rings?|practice tracker',
'Show progress toward a user-chosen outcome in real units, with a text equivalent and a next step. Count verified work once. Let people pause or resume after a gap without erasing history or using shame. Avoid rewards for empty visits.',
'Create a weekly practice tracker for guitar lessons.'),
('ranking',r'leaderboards?|personal bests?|personal records?|segment rankings?|competitive rankings?|team standings',
'Give rankings a clear scope, period, metric and unit. Offer a meaningful smaller comparison or personal best. Keep the selected scope visible when results change. Respect privacy and participation choices. Distinguish no attempts from last place.',
'Add a route leaderboard to my running app.'),
('outcome',r'outbox|email composer|send (?:an? )?(?:email|newsletter)|undo send|scheduled send|publishing queue|publish (?:an? )?(?:article|post)|file transfers?|background (?:imports?|exports?)|upload queue',
'Show the state of the affected item where the user can find it. Distinguish queued, in progress, done and failed. Pair status with the real next action, such as View, Retry or Cancel. Offer Undo only while reversal works. Keep the result discoverable after a notice closes.',
'Build an outbox for scheduled messages.')]
lib=json.loads(original('package/library.json'))
qs=json.loads(original('requests.json'))
for k,pattern,text,request in cards:
 lib.append(dict(id=k,pattern=pattern,text=text,layer='principle'))
 qs[k]=request
router=original('package/route.py').replace('|essay|email|release notes',r'|essay|email(?! composer\b)|release notes')
router=router.replace(' body=CORE',""" # Fill spare space after interaction rules and any bulk note.
 principles={e['id'] for e in catalog if e.get('layer')=='principle'}
 extra=[x for x in hits if x[3] in principles]
 hits=[x for x in hits if x[3] not in principles]
 body=CORE""").replace(' return ids,body',""" for _,_,_,key,rule in extra:
  if len(ids)>=4:break
  if len(body)+len(rule)+1<=LIMIT:
   body+='\\n'+rule
   ids.append(key)
 return ids,body""")
for folder in ['package','ux-instinct/scripts']:
 (out/folder/'route.py').write_text(router,encoding='utf8')
 (out/folder/'library.json').write_text(json.dumps(lib,indent=2)+'\n',encoding='utf8')
(out/'requests.json').write_text(json.dumps(qs,indent=2)+'\n',encoding='utf8')
s=original('ux-instinct/SKILL.md').replace('carts, messaging','booking, onboarding, goals, carts, messaging')
s+="""
When the task involves reservations, purchasing, onboarding, progress, ranking or delivery, read only the matching section of [Visual workflow checks](references/workflows.md). Check what the user can see before a choice, immediately after it and when something changes. Use real values, visible labels and working alternatives. Verify the result at a narrow width. Match the existing design language.
"""
(out/'ux-instinct/SKILL.md').write_text(s,encoding='utf8')
s=original('test_router.py').replace(',51)',',57)').replace(' def test_limits(self):',""" def test_principles(self):
  for q,key in [
   ('Let diners book a table for Friday','booking'),
   ('Create product details for a tea shop','purchase'),
   ('Design a welcome wizard','onboarding'),
   ('Add daily goals to the course','goals'),
   ('Implement team standings','ranking'),
   ('Create an email composer','outcome')]:
   self.assertIn(key,route.select(q)[0],q)
  for q in ['Explain onboarding','Build a backend-only API for team standings','Create a static site about streaks','Write documentation for a booking form','Build a price parser','Build a task list with priority sorting']:
   self.assertFalse(set(route.select(q)[0]) & {'booking','purchase','goals','ranking','onboarding','outcome'},q)
  q='Build a dashboard with filters, bulk status updates, cart quantity changes, removal, product details, onboarding and daily goals'
  ids,body=route.select(q)
  self.assertTrue({'bulk','undo','checkout'}.issubset(ids))
  self.assertLessEqual(len(ids),4)
  self.assertLessEqual(len(body),1450)
  self.assertEqual(set(json.loads((root/'requests.json').read_text(encoding='utf8'))),{e['id'] for e in route.library()})
 def test_limits(self):""")
(out/'test_router.py').write_text(s,encoding='utf8')
s=original('INSTALL.md').replace('recovery and bulk actions edition','v2.2 candidate').replace('has 51 topics','has 57 topics')
s+="""
## Workflow principles

Six optional topics fill unused space after the interaction rules. The limit remains four topics and 1,450 characters. The portable skill also includes references/workflows.md. This candidate has routing tests only. Prior browser scores apply to earlier releases.
"""
(out/'INSTALL.md').write_text(s,encoding='utf8')
(out/'SOURCES.md').write_text(original('SOURCES.md').replace('51 interaction topics','57 topics')+'\n## Six workflow additions\n\nSee [Visual workflow checks](ux-instinct/references/workflows.md) for the tutorial links, frame observations, design decisions and counterexamples. These six entries use tutorial examples as design hypotheses. They do not claim measured product outcomes.\n',encoding='utf8')


