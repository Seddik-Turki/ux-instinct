from pathlib import Path as P
import json,zipfile
src=P('../principles/release')
dst=P('release')
def read(n):return (src/n).read_text(encoding='utf-8-sig')
def put(n,s):(dst/n).write_text(s,encoding='utf8')
def dump(x):return json.dumps(x,ensure_ascii=False,indent=2)+'\n'
rules=json.loads(read('package/library.json'))
req=json.loads(read('requests.json'))
D={r['id']:r for r in rules}
def change(k,p,t):
 if p:D[k]['pattern']+='|'+p
 D[k]['extra']=t
def new(k,p,t,q):
 rules.append(dict(id=k,pattern=p,text=t))
 req[k]=q
change('bulk',r'work[ -]orders? (?:console|dashboard|queue|management)|dispatch (?:console|queue)|triage (?:queue|inbox)','For repetitive work offer multi-select when useful. Compute mixed/all by eligible IDs on this page, excluding locked rows. Keep failures visible and retry only failed IDs. Never repeat successes.')
change('chat',r'messenger|chatrooms?|team messages','Scope drafts including files to the conversation. Jump from a quote by ID, fetch its context and offer return. Anchor the visible message across prepends. Keep destination and composer reachable above the mobile keyboard.')
change('media',r'3d (?:model|exhibit|scene|showcase|explorer|preview|canvas|configurator|tour)s?','On interactive scenes handle lost capture and pointer cancellation. Reset restores camera, projection and pivot without losing edits.')
change('otp',r'(?:emailed|email|sms|sign.in|login) (?:access )?codes?','Accept one full paste including leading zeroes. Resending replaces the pending challenge and clears partial input. Ignore old replies. Commit once.')
change('validation',r'(?:registration|application|enrolment|enrollment) (?:portal|form|page)|submit (?:a |an )?(?:registration|application)','Wait for complete parts or submit before rejecting partial dates. Explain formats, link the summary to the failing input and preserve valid fields.')
change('upload',r'uploads?|import (?:files|recordings|photos|media)|ingest(?:ion)? (?:queue|workspace)','Distinguish transfer from processing and final readiness. Indicate indeterminate work honestly. Keep item errors visible. Resume at the failed stage without re-uploading successes.')
change('gallery',r'product (?:photos?|images?)|inspect (?:images|photographs|photos)','Provide visible single-tap navigation and position. Give measurements named axes and units in text. Keep product choices when switching views.')
change('purchase',r'product pages?|product variants?|choose (?:a )?(?:finish|variant|size)','Use the same selected variant for price, inventory, image context and cart writes.')
change('checkout',None,'Show guest entry where possible. Allow manual address fallback and editable billing copies. When revising fulfillment, recheck dependent payments and totals. Preserve edits through review. Name the final commitment and match it to the saved record.')
change('undo',r'automated (?:edits?|corrections?|changes?)|correction proposals?|ai (?:editor|edits?|suggestions?)','For assisted changes undo a scoped patch by stable ID. Preserve later unrelated edits and resolve overlap before overwriting. Separate text history from file creation and deletion.')
change('editor',r'editing (?:desk|workspace)|subtitle editor|subtitle files','Maintain independent history per document. Clone templates by value. Avoid merging unrelated edits into one undo step.')
change('edits',r'panel layout|arrange panels','Track revisions while saving. An older acknowledgement cannot clear newer dirty work. Flush queued changes and verify after reload.')
new('facets',r'spare[ -]parts?|accessories|faceted search|product comparison|compare products?|compatibility filters?','Parse intended item separately from compatible device or model. Match exact supported models, flag unknown compatibility and let people relax it. Combine values within a facet by OR and facets by AND. Keep comparison IDs across pages. Normalize equivalent units.','Build an accessories storefront with product comparison')
new('reviews',r'product reviews?|browse reviews|rating distribution|customer reviews?','Offer keyboard-operable filters on rating counts, mark active stars, update results and count together, and provide an obvious reset. Keep the full distribution visible.','Build a customer reviews panel')
new('timezones',r'time ?zones?|scheduling (?:desk|app|dashboard|tool|calendar)|recurring events?|weekly (?:events?|schedule|appointments?|meetings?)|birthdays?','Separate calendar dates from instants. Keep recurring local time anchored in the named source zone and convert each occurrence. Flag nonexistent times and disambiguate repeated times with offsets before saving. Never shift a date-only field through UTC.','Build a scheduling app for recurring events')
new('locale',r'arabic|rtl|multilingual|bilingual|language switcher|right.to.left|locali[sz]ed (?:site|app)','Persist an explicit language choice through navigation without losing the record. Set language and direction. Mirror table headings, cells and sort targets together. Isolate mixed scripts, code and punctuation while preserving logical copy order. Allow single names, Unicode and punctuation.','Create a bilingual directory')
new('charts',r'dashboards?|charts?|data visuali[sz]ation|time series|metric panels?','Make exact series, units, range and values available without hover or color. Label exceptions with text. Distinguish zero from missing. During refresh label stale data, keep useful context and let only the latest request replace values and labels.','Create a line chart for energy usage')
new('empty',r'empty states?|no results|no matches|zero (?:items|records|files)|intake workspace|first.use','Distinguish first use, no matches, denied access and failure. Offer creation or import, clear filters, permission help or retry respectively. Allow skipping optional setup. Remove stale private data on loss of access.','Create empty states for a project library')
new('consent',r'unsubscribe|subscription (?:settings|management|cancellation)|cancel (?:a |my )?subscription|consent (?:banner|dialog|settings)|cookie preferences','Make decline and exit easy to locate. Show the actual scope and timing of cancellation. Keep optional offers separate. Confirm persisted preferences after reload, with no silent reenrollment.','Build subscription settings')
new('progress',r'progress (?:bar|indicator)|export queue|processing (?:queue|status)|background tasks?','Show the affected operation and actual stage. Use measured progress or an indeterminate state. Make failures recoverable and distinguish closing a panel from cancelling the job.','Build an export queue')
new('availability',r'disabled (?:actions?|controls?|buttons?)|unavailable (?:controls?|actions?)','Explain unmet conditions near the action without relying on hover. Preserve readable labels and distinguish pending from unavailable. Recheck permission on action.','Fix disabled buttons in a form')
new('notifications',r'notification (?:settings|preferences|center|centre)|mute thread|alert preferences','Group low priority alerts. Offer channel and thread controls with clear scope. Request permissions in context and respect denial without prompting on every visit.','Create a notification center')
for folder in ['package','ux-instinct/scripts']:put(folder+'/library.json',dump(rules))
put('requests.json',dump(req))
put('test_router.py',read('test_router.py').replace(',57)',','+str(len(rules))+')'))
put('ux-instinct/SKILL.md',read('ux-instinct/SKILL.md').replace('booking, onboarding','localization, data charts, scheduling, subscription settings, product comparison, booking, onboarding')+"""
For stateful actions, follow the object by ID through one interruption. Check what survives a late response, a new selection or an edit before undo. When relevant, use [research examples](references/field.md) for boundary cases. Avoid adding controls unrelated to the task.
""")
for n in ['INSTALL.md','SOURCES.md']:put(n,read(n).replace('v2.2','v2.3').replace('57 topics','67 topics').replace('57 rules','67 rules'))
catalog=json.loads(P('../research-atlas/catalog.json').read_text(encoding='utf8'))
notes='# Field examples\n\nRead only a relevant section. These are proposed checks. Reports can describe past bugs.\n'
for r in catalog:
 if r['tier'] not in ['Video frame','Figure','Source text']:continue
 notes+='\n## '+r['topic']+' · '+r['rule']+'\n\n'+r['test']+' '+r['exception']+'\n\n['+r['author']+']('+r['url']+') · '+r['locator']+'\n'
put('ux-instinct/references/field.md',notes)
put('SOURCES.md',(dst/'SOURCES.md').read_text(encoding='utf8')+'\n[Field checks and source links](ux-instinct/references/field.md) include historical examples, reports and original test ideas. No video or image assets included.\n')
print(len(rules))


route=read('package/route.py').replace(' return ids,body', ''' # Keep optional details from crowding out other primary actions.
 for key in ids:
  note=indexed[key].get('extra','')
  if note and len(body)+len(note)+1<=LIMIT:body+=chr(10)+note
 return ids,body''')
for folder in ['package','ux-instinct/scripts']:put(folder+'/route.py',route)
