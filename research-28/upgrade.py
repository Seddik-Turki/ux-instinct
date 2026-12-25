"""Regenerate selector, catalogs, examples and versioned documents from 2.7."""
import json
from pathlib import Path
root=Path(__file__).resolve().parent
old=root.parent/'research-27/release'
out=root/'release'
def read(name):return (old/name).read_text(encoding='utf8')
def dump(name,s):(out/name).write_text(s,encoding='utf8')
a=json.loads(read('package/library.json'))
requests=json.loads(read('requests.json'))
index={row['id']:row for row in a}
def add(key,pattern,rule,example):
    a.append(dict(id=key,pattern=pattern,text=rule))
    index[key]=a[-1]
    requests[key]=example
index['chat']['pattern']+=r'|team channels?|group dms?|channel conversations?|direct messages?|chat rooms?'
index['editor']['pattern']+=r'|(?:collaborative|shared|rich.text|markdown|prose|manuscript) editors?|collaborative writing|word processor'
add('correction',r'(?:edit(?:ing)?|delet(?:e|ing)|recall(?:ing)?|retract(?:ing)?|unsend(?:ing)?|correct(?:ing)?|remov(?:e|ing)) (?:a |the |my |your |their |our )?(?:sent |last |own |previous |chat ){0,2}messages?|message (?:edits?|editing|deletion|recall|retraction)|unsend|delete for (?:me|everyone)',
    'Bind correction to message ID, room and revision. Keep the composer draft separate. On cancel or expired permission, preserve both original and unsent work. Distinguish local removal from recall. Respect the product policy for edits, copies and unavailable references.',
    'Allow people to edit their sent messages.')
add('forwarding',r'forward(?:ing)? (?:a |the |selected |private |chat |a selected ){0,2}messages?|message forwarding|forward (?:a |an )?(?:quote|excerpt|snippet)|share (?:a |an )?(?:chat excerpt|message excerpt)',
    'Review the exact excerpt and destination together before forwarding. Recheck sharing rights. Avoid carrying hidden history or active mentions across rooms. Distinguish copied content from a live reference. Test revoked access and a cancelled forward.',
    'Add message forwarding to our team chat.')
add('outbox',r'(?:offline|queued|pending|failed|duplicate|delayed|outgoing|undelivered) (?:messages?|chat|sends?)|message (?:queue|outbox|delivery|retry|duplicates?)|retry (?:a |the |sending |failed ){0,2}(?:send|messages?)|messages? (?:arrive|appear|show up|send|sent) twice|chat outbox',
    'Tie pending sends to stable operation IDs. Test a timeout after acceptance, switch rooms, then retry. Reconcile echoes and receipts with the original bubble. Preserve newer drafts. Without deduplication or confirmation, expose uncertainty and avoid automatic resend.',
    'Build an offline chat with queued messages.')
add('reviewedits',r'track(?:ed|ing)? changes|suggest(?:ed|ing)? (?:edits?|changes|mode)|inline (?:comments?|suggestions?|annotations?)|(?:accept|reject|resolve|review) (?:a |the |individual )?(?:suggestions?|revisions?|edits?)|document review|comment threads? on (?:text|paragraphs?)|redlin(?:e|es|ing)',
    'Anchor each suggestion or comment to its document and range through edits. Test duplicate text and an insertion above. If its target vanishes, flag it instead of guessing. Expose who changed what and where. Accept only the chosen change, preserving unrelated work.',
    'Build a document editor with tracked changes.')
add('versions',r'(?:merge|sync|save|editing|version|revision|autosave) conflicts?|(?:compare|restore|recover) (?:a |two |the |an )?(?:earlier |old |previous |older |document )?(?:versions?|revisions?)|version history|concurrent (?:edits?|editing)|conflicting (?:edits?|versions?|changes)|newer (?:copy|revision|version)',
    'Compare base revision, local edits and current saved state. Keep both candidates intact while reviewing. Cancel without overwriting. Recheck the revision at commit. Do not clear local recovery data until the chosen result is durably saved.',
    'Add version history to the collaborative editor.')
add('reentry',r'(?:recover|restore|resume|reopen|continue) (?:an? |the |my |their |your |unfinished |interrupted |saved |unsaved |previous ){0,4}(?:session|drafts?|progress|work|forms?|application|task|document|wizard|checkout)|(?:crash|draft|session|interruption|autosave) recovery|(?:pick up|continue|resume) where .*?left off|(?:after|across|on) (?:a |an |page |browser |tab |unexpected ){0,3}(?:reload|refresh|crash|restart|interruption|reconnect)|save (?:and|&) (?:resume|continue later|return later)|interrupted (?:flow|task|form|session)',
    'Resume only authorized, non-secret work for the same user and record. Restore the unfinished step and field when valid. Distinguish confirmed progress from pending work. Check for a newer revision. Never replay submissions. Test a switch of account and unavailable storage.',
    'Let applicants save and resume their application.')
add('picking',r'(?:ray ?cast(?:ing)?|hit[ -]?test(?:ing)?|object picking|pick(?:ing)? (?:a |an |the )?(?:part|object|mesh|component)s?|(?:part|object|mesh|box|rectangle|marquee|lasso) selection|select(?:ing)? (?:a |an |the |individual |overlapping ){0,2}(?:parts?|meshes|objects?|components?)|selection tree|scene tree|clickable (?:meshes|parts?|objects?)|click (?:on )?(?:a |the )?part)',
    'Pick against the current viewport bounds and camera after resize. Apply visibility, depth and lock rules. Keep tree and viewport selection on the same IDs. Suppress click after drag. For box selection match preview and commit in both directions. Cancel without changing the prior set.',
    'Add object picking in the 3D viewer.')
add('framing',r'(?:frame|focus on|orbit around|center on|zoom (?:in )?to|fit) (?:a |an |the |selected |active |individual ){0,3}(?:selection|parts?|objects?|meshes|mesh|components?|model|view)|(?:view|navigation|orientation) ?cube|(?:camera|view) (?:presets?|bookmarks?)|orthographic (?:projection|view|camera)|exploded (?:view|diagram|assembly)|(?:assembly|parts?) (?:viewer|explorer|inspector)',
    'Frame off-center bounds using the current aspect, projection and safe clipping. Orbit about the intended pivot. Orienting a view keeps its target. Cancel stale easing on new input. Test returning from close inspection to overview without losing selection or changing geometry.',
    'Build a 3D assembly viewer with camera presets.')
index['correction']['pattern']+=r'|(?:take back|change|amend) (?:a |the |my |their )?(?:last |sent |previous |chat )?message|(?:fix|correct) (?:a |my |the )?(?:typo|mistake) in (?:a |the |my |their )?(?:sent |chat )?message'
index['forwarding']['pattern']+=r'|(?:send|share) (?:a )?copy of (?:a |the |this )?message'
index['outbox']['pattern']+=r'|(?:chat |same )?messages? (?:appears?|arrives?|shows? up|sends?) twice|(?:chat|messenger|messaging) (?:that )?(?:works? |while )?offline'
index['reviewedits']['pattern']+=r'|propos(?:e|ed|ing) (?:edits?|changes) to (?:the )?(?:text|paragraphs?|manuscript|document)'
index['versions']['pattern']+=r'|overwrit(?:es?|ing) (?:my |their |the )?(?:changes|edits|work) (?:from|in|by|made)'
index['reentry']['pattern']+=r'|keep (?:my|your|their|the) place in (?:the |a )?(?:form|application|document|wizard|checkout)|(?:finish|complete|resume) (?:it |the form )?later'
index['picking']['pattern']+=r'|(?:choose|clicking|choosing) (?:on )?(?:a |the |an )?(?:part|object|component|mesh)'
index['framing']['pattern']+=r'|exploded (?:views|assemblies|diagrams)'
new=list(requests)[-8:]
assert new[0]=='correction'
s=read('package/route.py').replace("'panelcompare','insight'","'panelcompare','insight',"+','.join(map(repr,new)))
s=s.replace(" hits=[]",r""" scene=bool(has(r'3[- ]?d|webgl|three\.js|orbit controls|model viewer|scene graph|cad viewer|mesh viewer|assembly viewer|viewcube',text))
 hits=[]""",1)
s=s.replace("  if ms:hits.append",r"""  if e['id'] in {'picking','framing'} and not scene:continue
  if ms:hits.append""")
s=s.replace(" if has(r'cart|basket",r""" active={h[3] for h in hits}
 if active & {'correction','forwarding','outbox'}:
  include('chat')
  if not has(r'form|document|autosave|unsaved changes',text):
   hits=[h for h in hits if h[3]!='edits']
 if active & {'framing','picking'}:include('media')
 if active & {'reviewedits','versions'} and has(r'documents?|manuscripts?|editor|writing|prose|paragraphs?',text):include('editor')
 if has(r'cart|basket""")
s=s.replace(" scene=bool(has(r'3[- ]?d|webgl|three\\.js|orbit controls|model viewer',text))\n detail=[]"," detail=[]")
s=s.replace(" priority={'bulk':0", " priority={k:2 for k in "+repr(new)+"}\n priority.update({'bulk':0").replace("'navigation':3}","'navigation':3})")
s=s.replace(" if not intent(text)",r""" if has(r'(?:unit|integration|snapshot) tests?',text) and not has(r'and (?:build|fix|implement) (?:the )?(?:app|ui|component)',text):return [],'',False,[]
 if not intent(text)""")
s=s.replace("unexpected|break|build","unexpected|selects? the wrong|break|build")
s=s.replace("typos?|tracing",r"typos?(?! in (?:a |the |my |their )?(?:sent |chat )?message\b)|tracing")
s=s.replace("  if ms:hits.append",r"""  if e['id'] in {'framing','picking','correction','outbox','forwarding','reentry','reviewedits','versions'}:
   ms=[m for m in ms if not re.search(r'\b(?:without|omit|skip|exclude|no) (?:an? |the |any )?(?:[\w-]+ ){1,4}(?:or|and) (?:an? |the |any )?$',text[:m.start()])]
  if e['id']=='reviewedits' and has(r'music|playlist|shuffle|analytics pipeline|tracking pixel',text):continue
  if e['id']=='outbox' and has(r'delivery (?:costs?|pricing|fees?)',text):continue
  if e['id']=='reentry':
   ms=[m for m in ms if not re.match(r'(?:after|across|on) |(?:finish|complete|resume) .*later',m[0]) or has(r'drafts?|sessions?|editors?|checkout|progress|forms?|applications?|wizard|work|unsaved|input|lost|loses?|disappear\w*|unfinished|resume|place|survey|questionnaire|documents?|editing|step',text)]
  if ms:hits.append""")
for folder in ['package','ux-instinct/scripts']:
    dump(folder+'/library.json',json.dumps(a,ensure_ascii=False,indent=2)+'\n')
    dump(folder+'/route.py',s)
dump('requests.json',json.dumps(requests,ensure_ascii=False,indent=2)+'\n')
for name in ['test_router.py','test_evidence.py','INSTALL.md','SOURCES.md','ux-instinct/SKILL.md']:
    s=read(name).replace('),79)', '),87)').replace('79 topics','87 topics').replace('v2.7 design-first candidate','v2.8 design-first candidate')
    if name=='SOURCES.md':
        s=s.replace('87 topics','87 topics\n\n[Research update for 2.8](ux-instinct/references/reentry.md) links seven study abstracts and ten product guides to messaging, review, recovery and 3D inspection.')
    if name.endswith('SKILL.md'):
        s=s.replace('[conversations and viewers]', '[message corrections, document review, recovery and 3D selection](references/reentry.md), [conversations and viewers]')
    dump(name,s)
print(len(a),len(requests))


