from pathlib import Path as P
import json
s=P('../instinct/frozen/package/route.py').read_text()
data=json.loads(P('../instinct/frozen/package/library.json').read_text())
r={x['id']:x for x in data}
r['undo'].update(pattern=r'undo|delete actions?|(?:delete|remove|deleting|removing) (?:an? |the |selected |these |multiple )?(?:products?|items?|rows?|records?|entries|tasks?|transactions?|files?|lines?|orders?)|(?:line[- ]items?|items?|rows?|records?|cart|basket|products?|tasks?|files?) (?:removals?|deletions?)|(?:cart|basket) (?:drawer|sidebar|items?)|(?:bulk|batch) delet(?:e|ion)s?',text='For reversible removal, including quantity reaching zero, remove immediately and offer a visible Undo button outside the removed row, even when empty. Snapshot ID, quantity and position first. Restore once without losing intervening edits. Restore focus and totals. Expire stale recovery on checkout. Confirm irreversible actions instead.')
r['bulk'].update(pattern=r'(?:bulk|batch|mass)[ -](?:(?:order|ticket|task|record|item|row|customer|inventory|shipment|payment|product|status|state|price|owner|assignee|tag|field|category|role|priority|label|shipping|fulfillment)[ -]){0,3}(?:actions?|changes?|operations?|updates?|edits?|deletes?|deletions?|assignments?|assign|move|approve|archive|processing)|multiple rows|selected (?:tasks?|records?|rows?|orders?|tickets?|products?|items?)|(?:update|change|assign|approve|archive|delete|edit|mark|move|ship) (?:the )?(?:status of )?(?:multiple|several|many|all selected) (?:orders?|rows?|products?|tasks?|tickets?|items?|records?)|(?:orders|rows|tickets|records|products|items|tasks) (?:in bulk|at once)',text='Key selections by record ID. Unless cross-page selection is explicit, select only visible rows. Clear selected IDs on every search, filter or page change, including Back. Returning must not revive checks. Show count and scope before applying. Submit a snapshot once. Keep later picks separate from pending results. Reset confirmation text on dismissal.')
r['navigation']['text']='Restore shareable non-sensitive filters, search and page from URL on load and history traversal. Keep private searches in session history. Push detail once. Back restores rows, controls, focus and scroll. Preserve unrelated keys.'
r['checkout']['text']='Retain cart quantities through reload and Back. Bound quantities and recalculate totals. After rendering, restore focus to the same row action. Escape closes an open cart overlay and returns focus to its opener. Recheck stock and prior submissions before retrying. Never persist payment secrets.'
r['checkout']['pattern']+=r'|cart (?:page|removal|management|editor|contents|lines?)'
r['chat']['text']='Enter sends nonblank chat. Shift+Enter inserts a newline. Ignore composing Enter including keyCode 229. Keep a draft per conversation. Restore failed text in the composer if still empty. Never overwrite a newer draft on success or failure. Keep failed messages recoverable.'
s=s.replace(" if has('(?:edits?",r""" # Infer related behaviors only in the relevant domain, after intent filtering.
 indexed={e['id']:e for e in catalog}
 def include(key):
  if key in indexed and not any(h[3]==key for h in hits):
   hits.append((-1,len(text),0,key,indexed[key]['text']))
 if has(r'cart|basket|checkout',text) and has(r'removals?|deletions?|remove|delete|decrement|quantity (?:changes?|controls?|updates?|adjustments?)|change quantities|edit quantities|adjust quantities',text):
  if not has(r'(?:remove|delete) (?:the )?(?:cart|basket|checkout) (?:icon|badge|link|button)|(?:no|without|disable) (?:item )?removal',text):
   include('checkout')
   include('undo')
 if has(r'(?:no|without|disable|omit|exclude) (?:an? )?undo',text):
  hits=[x for x in hits if x[3]!='undo']
 if has(r'(?:no|without|disable|omit|exclude) (?:any )?(?:bulk|batch|mass) ',text):
  hits=[x for x in hits if x[3]!='bulk']
 if has('(?:edits?""")
s=s.replace(' for e in library() if entries is None else entries:', ' catalog=library() if entries is None else list(entries)\n for e in catalog:')
s=s.replace(" if worklist:\n  hits.sort(key=lambda x:(x[3]!='bulk',x))"," priority={'bulk':0,'undo':1,'checkout':2,'navigation':3}\n if worklist or any(x[3]=='undo' for x in hits):\n  hits.sort(key=lambda x:(priority.get(x[3],4),x))\n else:hits.sort()").replace('(hits if worklist else sorted(hits))[:4]','hits').replace('  if len(body)+1','  if len(ids)==4:break\n  if len(body)+1')
s=s.replace('Verify Back and Forward against the actual controls and rows. Offer recovery from no matches. Escape clears focused search outside composition. Preserve the host design and existing operations.', 'Check Back and Forward with real rows. Offer recovery from no matches. Escape clears focused search outside composition.')
for d in ['frozen/package','frozen/ux-instinct/scripts']:
 P(d,'route.py').write_text(s,encoding='utf8')
 P(d,'library.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
p=P('frozen/ux-instinct/SKILL.md')
s=P('../instinct/frozen/ux-instinct/SKILL.md').read_text().replace('especially carts,','including reversible removal, bulk status changes, carts,')
s+='\nFor cart quantity changes or item removal, consider recovery even when the brief omits Undo. For batch editing or status changes on selected records, check selection scope across filtering and page changes. Preserve explicit product choices. Integrate recovery into the existing UI and avoid explaining conventions in extra panels.\n'
p.write_text(s)

