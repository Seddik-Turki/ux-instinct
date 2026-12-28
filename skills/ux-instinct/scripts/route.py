"""English request router. No prompt storage, network call or model dependency."""

import sys,json,re

from pathlib import Path

HERE=Path(__file__).resolve().parent

CORE = ("Patch existing behavior in place. Preserve the resting screen, styles, content, renderer and storage keys. "

        "Skip absent features. Prefer existing controls and native behavior. Keep necessary actions accessible and contextual. "

        "Test startup and success. Simulate failures only in tests, never on launch. Compare the screen.")

STAGE = ("UX Instinct - Design first. Follow the brief and design skill. For new UI, implement the visual draft and primary flow first. "

         "For existing UI, start from the current design. Then, before finishing, load local interaction checks from the project root with ")

LIMIT=1450

# Actions whose names also appear in descriptions, screenshots and usage reports.
SCOPED_ACTIONS={'deviceaccess','voice','preview','viewmode','transfer','rowactions','invite','sharing',
         'relationship','moderation','saveditems','discount','reminders','returnpath','handoff','personalization'}

def library():

 return json.loads((HERE/'library.json').read_text(encoding='utf8'))

def has(pattern,text):return re.search(r'\b(?:'+pattern+r')\b',text)

def intent(text):
 if 'noninteractive' in text and angular_edit(text):text=angular_context(text)

 if has(r'(?:unused imports?|test double|alternative names|typos?(?! in (?:a |the |my |their )?(?:sent |chat )?message\b)|tracing for|telemetry for|dependency versions?|generate fixtures|mock server|lint errors?)',text) and not has(r'and (?:build|wire|implement|fix)',text):return False

 text=re.sub(r'\b(?:no|without|avoid) (?:any )?(?:backend|server|database|api) changes?\b|\b(?:do not|don.t) (?:change|touch|modify) (?:the )?(?:backend|database|server|api)\b',' ',text)

 # Filter the requested work, not every mention of a service or a file.

 if re.match(r'^(?:please )?(?:change|adjust|update) (?:only|just) (?:the )?[^.;!?]{0,60}\b(?:background|colou?r|font|spacing|styling) (?:to|of)\b',text) and not has(r'and|then|also',text.split('.')[0]):return False

 # Separate building a documentation interface from writing its content.
 if has(r'(?:build|create|implement|design|fix) (?:an? |the )?(?:docs|documentation) (?:site|website|portal)',text):
  text=re.sub(r'\b(?:docs|documentation) (?=site|website|portal)','help center ',text)
 if re.match(r'^(?:please )?(?:(?:just|only) (?:change|adjust|update)|(?:change|adjust|update) (?:just|only)) (?:the )?(?:colou?r|font|spacing|styling) of ',text) and not has(r'and|then|also',text):return False

 if has(r'noninteractive|static (?:promo|promotional|marketing) (?:web ?page|page|site)|(?:still|static) (?:web |display |banner )?ad(?:vertisement)?|static (?:page|site|brand|content|landing|ad|advertisement|poster|mockup)|css.only|styl(?:e|ing) only|colou?r only|change only the colou?r|backend.only|api.only|without changing behavio[u]?r',text):return False

 if has(r'(?:review|revise|improve|change|update) (?:the )?(?:wording|microcopy|copy)|design critique|(?:analytics|logging|telemetry) (?:for|to)|(?:csv|data) export|(?:a |the )?(?:flaky |unit |integration |snapshot )?tests? (?:for|suite)|(?:to|in) (?:postgres|mysql)|(?:a |the )?spreadsheet (?:of|for)|(?:in|on) the server|python class|a11y report',text) and not has('frontend|web ui|client.side|button|interactive',text):return False

 if re.match(r'^(?:please |can you |could you )*(?:summari[sz]e|translate|proofread|calculate|explain|describe|document|compare|classify|analyse|analyze|extract|rewrite|rename|review the wording|how do i|how can i|what (?:does|is|are)|why is)\b',text) and not has(r'(?:then |and )(?:build|fix|implement|wire|add|repair)',text):return False

 # Distinguish a report inside the requested app from a request to write a report.
 if has(r'(?:build|create|make|design) (?:an? |the )?(?:[\w-]+ ){0,3}(?:desk|workspace|app|dashboard|editor|board)',text) and has(r'(?:edit|write|draft) (?:a |the )?report and (?:message|chat with) (?:the |our |a )?[\w-]+',text):
  text=re.sub(r'\b((?:edit|write|draft) (?:a |the )?)report(?= and (?:message|chat with) )',r'\1project report',text)
 # A script inside a production workspace can be editable prose.
 if has(r'3[- ]?d|webgl',text) and has(r'set design|productions?|theat(?:re|er)|film|stage|rehearsal',text) and has(r'workspace|planner|studio|app|editor',text) and has(r'chat|messaging',text) and not has(r'python|javascript|powershell|shell|bash|node\.?js|automation|deploy|run the script',text):
  text=re.sub(r'\b((?:edit|write|draft|update) (?:(?:a|the) )?)script(?=[.,;!?]|$| and\b)',r'\1screenplay',text)
 editor_ui=has(r'(?:build|create|make) (?:an? |the )?(?:project board|workspace|app|editor)',text) and has(r'(?:team |live )?chat',text) and prose_list(text)
 if has(r'(?:write|draft|update|create|generate|edit|add) (?:an? |the |some )?(?:draft )?(?:docs?|documentation|unit tests?|blog|readme|article(?! editor\b)|tutorial|report(?! (?:an? |this |the )?(?:abuse|spam|abusive (?:content|posts?|messages?)|post|comment|user|message) (?:button|flow|dialog|form)\b)|essay(?! editor\b)|email(?! composer\b)|release notes|summary|migration|sql|script(?! editor\b)|python|tests? for|copy for)|save (?:the |this )?(?:csv|json|xml) as',re.sub(r'\b(?:edit (?:the )?summary|write (?:a )?tutorial|(?:write|draft|edit|update) (?:an? |the )?essay)\b',' ',text) if editor_ui else text):return False

 if has(r'sql|migration|database|server that|api endpoint|backend|spreadsheet analysis|log file|server logs?|csv file|cli command|shell script|parser|changelog|documentation|transcript(?! editor\b)',text) and not has(r'frontend|web ui|client.side|user interface|(?:build|implement|wire|fix|create) (?:an? |the )?(?:form|button|component|widget|page|screen)',text):return False

 if re.match(r'^(?:please )?(?:redirect|return|go back) (?:[\w-]+ ){0,5}(?:after|following) (?:sign[ -]?in|log[ -]?in|authentication|verification|payment|checkout)\b',text):return True
 if re.match(r'^(?:please )?(?:(?:switch|toggle) between (?:list|grid|table|map|cards?|board) and |move (?:selected )?(?:items|users|members|rows) between (?:two |the )?lists\b)',text):return True
 if re.match(r'^(?:please )?(?:filter|search)\b',text) and has(r'messages?|replies',text) and has(r'conversations?|chats?|channels?|rooms?|threads?',text):return True
 if re.match(r'^(?:please )?recover (?:my |the )?unsent (?:messages?|repl(?:y|ies)|drafts?)\b',text) and has(r'channels?|threads?|rooms?',text):return True
 if re.match(r'^(?:please )?(?:pick|select|click|tap)\b',text) and has(r'3[- ]?d|webgl|three\.js|model viewer',text):return True
 return bool(has(r'save (?:my |the |our )?(?:form|answers|progress)|zoom|center|centre|focus on|help me (?:find|search|look up)|delete|archive|rework|closes?|vanish(?:ed|es)?|hangs?|stops? working|unexpected|duplicated|moves? to (?:a |the )?(?:different|wrong)|selects? the wrong|break|build|implement|create|fix|wire|add|make|enable|repair|finish|improve|provide|support|keep|prevent|change|design|allow|display|show|render|update|let|restore|handle|copy|give|ensure|develop|need|want|audit|review|integrate|remove|replace|bug|broken|breaks?|los(?:e|es|t)|disappears?|unexpectedly|reappear\w*|fails?|cancel\w*|jump\w*|stuck|captures?|disappear|keeps|won.t|can.t|stop|flashes|freezes|blocks|resets?|instead|should|can.t|doesn.t|won.t|not working|does not|cannot|unable|twice|when i|on click|on submit|interactive|frontend|website|web app|ui',text))

"""Selector fragment. Injected into the standalone route.py during the build."""

def delivery_scope(text):

 if has(r'e-?mail (?:client|inbox|outbox|application|app)|mail client|transactional outbox|outbox worker|outbox schema',text) and not has(r'chat|messenger|direct messages?',text):

  return ''

 feature=r'(?:(?:an?|the|any) )?(?:(?:chat|message|local|shared) )?(?:outbox|offline (?:sending|mode|chat|messages?)|online ?/ ?offline (?:switch|toggle))'

 text=re.sub(r'\b(?:without|no|omit|exclude|skip|disable|avoid|do not add|don.t add|remove) '+feature+r'(?:\s*(?:,|and|or|nor)\s*'+feature+r')*\b',' ',text)

 return re.sub(r'\b(?:outbox (?:icon|logo|illustration|copy|metrics)|no connection indicator)s?\b',' ',text)



def contextual(text,scene,include):

 # Require both a domain and evidence of an action. Local negation must not

 # suppress a second, unrelated feature later in the same request.

 def requested(expr):

  for m in re.finditer(r'\b(?:'+expr+r')\b',text):

   if not re.search(r'\b(?:no|without|remove|avoid|skip|exclude|omit|disable|don.t add|do not add) (?:the |a |an |any )?$',text[:m.start()]):

    return True

  return False

 def within(left,right):

  return has(r'(?:'+left+r')\b[^.;!?]{0,82}\b(?:'+right+r')',text)

 def related(left,right):

  return within(left,right) or within(right,left)

 # Infer user-facing surfaces from verbs and their objects.

 personal=r'(?:private|direct) messaging|exchange (?:private |direct |text )?messages|message (?:one another|each other)|(?:talk|chat|communicate) (?:with|to) [\w -]{1,42} in (?:private |group )?(?:threads?|rooms?)'

 if requested(personal) or (requested(r'dms') and not has(r'document management|database migration|degrees minutes',text)):

  include('chat')

 if requested(r'(?:live )?support (?:widget|panel|window|bubble)') and has(r'type|reply|write|ask|conversation|send|agent',text):

  include('chat')

 conversation=r'messenger|chat|messaging|conversation[s]?|direct messages?|group messages?|chat rooms?'

 # Local filtering belongs to the conversation even without a composer.
 message_data=r'event bus|message broker|email inbox|mail client|email messages|message bus|dead.letter queue|error messages?|kafka|rabbitmq|server.side api|analytics (?:chart|report|dashboard)|message filtering (?:metrics|statistics|analytics)'
 if has(conversation+r'|channels?|rooms?|threads?',text) and not has(message_data,text):
  # A room and its unsent work can identify chat without naming the app.
  work=r'(?:unsent|unfinished|sent) (?:drafts?|messages?|repl(?:y|ies))|draft (?:repl(?:y|ies)|messages?|indicators?|badges?|text)|drafts'
  if (requested(work) and related(work,r'channels?|rooms?|threads?')
      and not has(r'analytics|reports?|counts?|metrics|marketing|dashboards?|e-?mails?|draft rooms?|draft picks?',text)):
   include('chat')
  if requested(r'(?:filter|search)(?:ing)? (?:for |over |through )?(?:the |my |our |all )?(?:loaded |visible |recent |channel |room |thread |chat )?(?:messages?|replies|message list)|messages? searchable|message filter(?:s|ing)?'):
   include('findmessage')

 if has(conversation,text):

  if requested(r'(?:signal|reception|connectivity|service|network) (?:drops?|cuts? out|fails?|goes away)|(?:patchy|spotty|poor|intermittent|unreliable) (?:connectivity|reception|signal|internet)|pending sends?|messages? (?:waiting|queued) (?:to (?:go out|send)|for delivery)'):

   include('outbox')

  if requested(r'chat search|(?:find|look up|search for) (?:an? |the )?(?:phrase|word|message|term|text) (?:in|across|within)'):

   include('findmessage')

 writing=r'proofread\w*|authors?|writers?|writing|poems?|novels?|chapters?|paragraphs?|translat(?:ion|or)s?|bilingual|text editor|manuscripts?|editorial|copyediting'

 if has(writing,text):

  if requested(r'(?:proposed|suggested) (?:edits?|changes?|rewrites?|translations?|wording|replacements?|revisions?)|suggestions?') and has(r'accept(?:ed|ing)?|reject(?:ed|ing)?|approve(?:d)?|dismiss(?:ed)?',text):

   include('reviewedits')

  if requested(r'write (?:and (?:edit|revise) )?(?:chapters?|manuscripts?|short stories|novels?|poems?)'):include('editor')

  if requested(r'(?:named|labelled|labeled|saved) checkpoints?'):include('snapshots')
 if has(r'codemirror|editors?|documents?|notebooks?',text) and requested(r'(?:save|restore|create|overwrite) (?:an? |the |my |saved )?checkpoint'):
  include('snapshots')

 if has(r'forms?|surveys?|questionnaires?|journals?|editors?|documents?',text) and requested(r'saves? (?:all |my |our )?(?:work|changes|answers) automatically'):

  include('edits')

 if has(r'forms?|surveys?|questionnaires?|journals?|editors?|documents?',text) and requested(r'(?:save|store|keep|remember)s? (?:my |the |our )?(?:answers|progress|work|changes|draft|what i write) (?:as (?:the user|users?|i|you) types?|while typing|in the background)'):

  include('edits')

 if scene:

  if requested(r'(?:tree|hierarchy) of (?:parts|components|objects|meshes)|(?:linked |interactive )?(?:parts?|components?) list') and has(r'viewport|exploded|explorer|inspect\w*|interactive|linked|select\w*|viewer|clickable|hierarchy|tree',text):

   include('selectiontree')

  if requested(r'(?:(?:translation|rotation|scale|transform) (?:and )?){1,3}handles?'):include('manipulation')

  if requested(r'(?:tap|pick|click|select)(?:ing)? (?:an? |the )?(?:piece|mesh|part|component|object|gear)'):include('picking')



 # Require an action and a relevant object before expanding a shorthand request.

 # Infer message delivery only where both content and transmission are present.

 message=r'messages?|posts?|notes?|replies'

 linked=r'offline|outages?|disconnected|reconnect\w*|los(?:e|es|ing) (?:\w+ )?(?:connection|signal|service)|out of range|(?:internet|network|connection) (?:comes? back|returns?|is back|comes and goes)'

 transport=r'send\w*|sent|unsent|pending|deliver\w*|queue\w*|go(?:es)? out'

 talk=conversation+r'|chats|dms|chatrooms?|chat channels?'

 channel=r'channels?|chatrooms?|rooms?'

 medium=has(talk,text) or related(r'messages?',channel)

 internal=r'message (?:bus|broker|queue|log)|error messages?|logs?|kafka|email|e-mail|mail client|notifications? service'

 if not has(internal,text) or has(talk,text):

  scoped=delivery_scope(text)

  if (medium or has(r'messages?',text)) and requested(linked) and requested(transport) and has(linked,scoped) and has(transport,scoped) and not has(r'offline (?:presence|indicator|badge|status)',text):

   include('outbox')

  lookup=r'find|look up|search(?:ing)?'

  if medium and requested(lookup) and (within(lookup,r'said|wrote|posted|messages?|remarks?|posts?|chats?|conversations?') or within(lookup,r'(?:all|across|within|in) (?:the |my |our |their )?channels?')) and not within(lookup,r'(?:a |an |the )?(?:new |existing |unused |available )?(?:user|member|contact|channel|chat room)\b'):

   include('findmessage')



 authoring=r'write|writing|draft(?:ing)?|compos(?:e|ing)|revis(?:e|ing)'

 if not has(r"book reviews?|bookstore|bookshop|reading list",text) and requested(authoring) and within(authoring,r'novels?|books?|chapters?|long[- ]form prose|manuscripts?') and has(r'online|workspace|app|tool|place|browser|editor|website|interface',text):

  include('editor')

 if has(r'docs?|documents?|manuscripts?|writing workspace',text) and requested(r'(?:old(?:er)?|past|previous|prior|earlier|saved) (?:drafts?|versions?|revisions?)|(?:dated|revision|edit) history'):

  include('versions')

 save=r'(?:save|store|keep|remember|record)s?'

 if has(r'forms?|surveys?|questionnaires?|journals?|editors?|documents?|applications?|answers|responses',text) and requested(save) and within(save,r'as (?:\w+ ){1,3}(?:go|work|write|types?|fill|answer|edit)|while (?:typing|writing|editing)|automatically|in the background'):

  include('edits')

 # Separate incomplete entry from reporting and post-submission analysis.

 form=r'forms?|surveys?|questionnaires?|application (?:form|flow)|applicants?'

 answer=r'(?:my |the |their |our |your )?(?:(?:unfinished|partial|incomplete|unsent|partially completed) )?(?:answers?|responses?|progress|work|drafts?)'

 if has(form,text) and not has(r'analytics|dashboard|statistics|count (?:the )?(?:number|unfinished|incomplete|partial)|(?:weekly|monthly) report',text):

  action=r'(?:save|record|store|remember|retain|preserve|keep)s?'

  stash=r'(?:automatically )?(?:'+action+r') '+answer

  resume=r'(?:leave|leaves|exit|exits|stop|stops|close|closes|quit|quits) (?:early|halfway|midway|mid[- ]?way|before|the tab)|across visits|between sessions|come back'

  if requested(stash):

   if related(stash,resume) or has(r'(?:unfinished|partial|incomplete|unsent|partially completed) (?:responses|answers)',text):include('reentry')

   if related(stash,resume+r'|automatically|as (?:each|any|a) field changes?|during entry') or requested(r'automatically (?:'+action+r') '+answer):include('edits')

 if scene:

  part=r'parts?|components?|pieces?|objects?|meshes|props?|elements?|items?|furniture|gears?'

  chosen=r'pick(?:ed)?|select(?:ed|ing|ion)?|chosen|active|clicked'

  focus=r'closer look|up close|close[- ]up view|cent(?:er|re)(?:s|ed|ing)? (?:on|it|the selection)|tightly (?:it is )?framed'

  if requested(focus) and related(chosen,part) and related(focus,part):include('framing')

  move=r'move|position|translate|place|reposition'

  turn=r'turn|rotate|spin|orient'

  direct=r'(?:(?:'+move+r') and (?:'+turn+r')|(?:'+turn+r') and (?:'+move+r')) (?:the |my |each |a |an |selected |individual |chosen |active ){0,3}(?:'+part+r'|things|stuff)'

  properties=r'(?:position|location) and (?:orientation|angle|rotation)'

  edit=r'change|changing|set|adjust|edit|modify|update'

  if requested(direct) or (requested(edit) and within(edit,properties) and requested(properties) and related(properties,part) and not related(properties,r'camera|viewpoint|viewport|read[- ]only')):

   include('manipulation')



 if scene:

  part=r'parts?|components?|pieces?|objects?|meshes|props?|elements?'

  if requested(r'tree|hierarchy|outline') and has(part,text) and requested(r'select\w*|highlight\w*|linked|sync\w*'):

   include('selectiontree')

  if requested(r'click|tap|pick|select') and has(r'on the model|in the viewport|on the mesh',text) and has(part,text):

   include('picking')

  focus=r'zoom(?: in)? on|(?:center|centre|fit|frame|focus)(?: the (?:3d )?(?:view|camera))?(?: on)?'

  if requested(focus) and related(focus,part) and requested(r'pick(?:ed)?|select(?:ed|ion)?|chosen|active|clicked'):

   include('framing')

 if requested(r'proposed corrections?') and has(r'document|writing|manuscript|passage|text|editors?',text) and has(r'accept|reject',text):

  include('reviewedits')

 if scene and requested(r'parts (?:tree|hierarchy)'):

  include('selectiontree')

 if requested(r'(?:reviewer|copy ?editor|translator|editorial) suggestions?') and has(r'translations?|translator(?:[’\x27]s|s[’\x27])? desk|bilingual|writing|manuscript|copy ?desk|document|editing|editable|editors?',text):

  include('reviewedits')

 if has(r'forms?|sign[- ]?up|applications? (?:process|wizard)|registration wizard',text) and requested(r'saved (?:applications?|submissions? in progress)'):

  include('reentry')

 chat=r'chat|messag(?:ing|es?|er)|messenger|conversations?|team inbox|group inbox|team channels?|group members|group dms?'

 if has(chat,text) and not has(r'message broker|queue depth|service bus|message bus|error message|validation message|message of the day',text):

  if related(r'(?:team|shared|group|staff) inbox|channels?',r'channels?|exchange (?:notes|messages)|reply|threads?|discuss|communicate'):

   include('chat')

  # An outbox in a conversation may be named separately from the app.

  full_text=text

  text=delivery_scope(text)

  exchange=r'exchang(?:e|ing) (?:(?:private|direct|team|short) )?messages with'
  mutual=has(exchange,text) and not has(r'(?:never|cannot|not|disable|without|preview|read|view|avoid|prevent|no) (?:allowing |let \w+ )?'+exchange,text)
  if (mutual or has(r'chats?|chatrooms?|messaging|messengers?|conversations?|team channels?|direct messages?|group dms?|message composer',text)) and not has(r'transactional outbox|email outbox|outbox pattern|outbox table|outbox worker|outbox relay',text):

   # A general connectivity control in a conversation changes message delivery.
   switch=r'offline (?:switch|toggle)(?=$|[.,;!]| (?:and|or|for (?:chat|messag(?:ing|es?)))\b)'
   if requested(switch) and not has(r'(?:downloads?|reading|reader|maps?|music|audio|video|playback|translation|dictionary|glossary|visibility|presence|status|availability)(?: only)? offline (?:switch|toggle)|(?:chat|messages?|messaging) (?:is |are )?online.only|(?:no|without|omit|exclude|disable|avoid|remove|skip|do not (?:add|include|provide|allow)) (?:an? |the |any )?offline (?:switch|toggle)',text):
    include('outbox')
   if requested(r'outbox(?! (?:icons?|logos?|copy|illustrations?|schema|metrics))|offline (?:sending|mode)|unsent messages?|(?:online ?[/\-] ?offline|offline ?[/\-] ?online) (?:switch|toggle|mode)|(?:network|connection) (?:switch|toggle) for going offline|(?:sent |outgoing )?(?:posts?|messages?) wait for (?:a |the )?(?:connection|network|reconnect)'):

    include('outbox')

  if requested(r'no (?:signal|connection|service)|without (?:a |an )?(?:connection|signal|internet)|intermittent (?:connection|service|connectivity)|unreliable (?:connection|internet|network)|(?:network|connectivity|connection) (?:cuts? out|drops?|flaky|issues)|(?:lose|loses|losing|lost) (?:the )?(?:connection|signal|internet)') or related(r'messages?|send|sends|sent|deliver(?:y|ed)?',r'twice|duplicat(?:e|ed|es)|double send|resend|retry'):

   include('outbox')

  text=full_text

  if related(r'(?:send|copy|pass|share|forward) (?:a |the |this |an? existing )?(?:post|message|excerpt|note|reply)',r'(?:room|thread|group|channel|conversation) (?:to|into) another|(?:to|into|with) (?:a different|another|a second|other) (?:room|thread|group|channel|conversation)'):

   include('forwarding')

  if requested(r'(?:retract|recall|take back|correct|withdraw|amend) (?:what|something) (?:i|we|they|you) (?:just |already )?(?:sent|posted|wrote)'):

   include('correction')

 if has(r'editor|writing app|notes? app|notebook|documents?|journal|forms?|composer|workbook|manuscript|article|chapter|word processor',text):

  if requested(r'auto sav(?:e|ing)|automatic saving|(?:saves?|saving)(?: (?:changes|my work|it|notes))? (?:as (?:i|you|we|users?) type|in the background|automatically|on blur)|background sync|(?:slow|delayed|late|pending|overlapping) saves?|(?:loses?|drops?|lost|overwrites?) (?:my |the )?(?:latest|last|newer) (?:edits?|changes?|characters?|keystrokes?|words?)'):

   include('edits')

 doc=r'manuscript|chapter|document|paragraphs?|passages?|essay|article|contract|collaborative writing|prose|word processor'

 if has(doc,text):

  if requested(r'mark ?up (?:a |the |an )?(?:chapter|manuscript|document|passage|paragraph|contract)|(?:accept|reject|approve|dismiss|propose|review) (?:each |individual |the |suggested |pending )?(?:edits?|changes?|revisions?)|(?:leave|add|attach|place|pin) (?:a |an |inline )?(?:notes?|comments?|feedback|annotations?) (?:on|to|beside|against) (?:a |the |specific |selected |highlighted ){0,3}(?:passages?|paragraphs?|text|sentences?|phrases?|selections?)') or related(r'comments?|suggestions?|annotations?',r'wrong (?:paragraph|place|sentence|passage|text)|(?:drifts?|moves?|jumps?) (?:after|when|to)'):

   include('reviewedits')

  if requested(r'revision history|previous drafts?|earlier revisions?|(?:browse|inspect|view|compare) (?:earlier|prior|older|previous) versions?|compare drafts?'):include('versions')

 progress=r'forms?|wizard|survey|questionnaire|(?:permit|grant|festival|job|college|loan|membership|registration|visa|award|funding) applications?|application (?:form|process|flow)|submissions?|registration|unsaved (?:edits?|work)|drafts?|checkout|unsent answers|unfinished work'

 if has(progress,text):

  later=r'(?:save|return|finish|continue|complete|resume) (?:it |this |the form |for |it for )?later|(?:leave|stop|pause) and (?:return|come back|finish|continue)(?: later)?|(?:come|comes|coming) back|start (?:today|on \w+) and (?:finish|complete|continue) (?:tomorrow|on \w+|later)'

  interrupted=r'(?:restart|reload|refresh|crash|reconnect|reopen)(?:ed|s|ing)?|closed? (?:the |a )?tab|lost (?:the )?connection'

  loss=r'vanish(?:ed|es)?|disappear(?:ed|s)?|lost|los(?:e|es|ing)|gone|start (?:all )?over|reset(?:s)?|blank|wipe(?:d|s)?|retain|keep|preserve|recover|restore'

  if requested(later) or related(interrupted,loss):include('reentry')

 if scene:

  if requested(r'(?:scene|component|model|assembly|object|part) (?:tree|hierarchy)|(?:select|selects|highlight|highlights) (?:the |a |an |matching |corresponding )*(?:objects?|components?|parts?|meshes?)|(?:tap|click|pick|select)(?:ping|ing)? (?:on )?(?:the |a |an |one )?(?:bolt|keycap|wheel|gear|screw|panel|component|mesh|part|object)'):

   include('picking')

  if requested(r'(?:view|orientation|navigation) cube|(?:bring|brings|move|moves) (?:the |a |one |chosen |selected |active )*(?:part|mesh|object|selection|component) into view|inspect (?:the |a |an |selected |active |chosen )*(?:object|part|mesh|component|selection) (?:up close|closely|in detail)|fit (?:the )?selection|(?:zoom|focus|frame) (?:on |to )?(?:the )?selected'):

   include('framing')





 if requested(r'(?:suggestions?|suggesting) mode') and has(r'editor|writing|document|authors?|manuscript|draft',text):

  include('reviewedits')

 if has(chat,text):

  if related(r'chat|messages?|posts?|repl(?:y|ies)',r'(?:duplicated?|duplicates|duplicating|delivered twice|posted twice|sent twice|double posted|double sent)'):

   include('outbox')

  if requested(r'(?:withdraw|retract|unsend|recall|correct|edit|modify|remove) (?:a |the |my |their |your |last |previous |sent |own ){0,4}(?:post|reply|note)') and not has(r'blog post|article post|wordpress|news feed',text):

   include('correction')

 if has(doc+r'|writers?|writing|editors?|selected (?:text|sentences?|paragraphs?)',text):

  if requested(r'(?:comment|annotate|leave feedback) (?:on |in |beside )?(?:a |the |individual |highlighted |selected |specific ){0,3}(?:passages?|paragraphs?|text|sentences?|phrases?|selections?)') or related(r'feedback|annotations?|comments?|suggestions?',r'(?:moves?|shift(?:s|ed)?|jump(?:s|ed)?|attach(?:es|ed)?) to (?:a |the )?(?:wrong|different|another|adjacent) (?:passage|word|paragraph|sentence|section|line)'):

   include('reviewedits')

 if has(progress,text):

  pause=r'(?:sav(?:e|es|ing|ed)|start(?:ed|ing)?|begin|leave|pause|return|resume|finish(?:ed)?|complet(?:e|ed|ing)|come back|pick up)'

  defer=r'(?:later|tomorrow|another day|next (?:week|month|day|session)|when .*?returns?)'

  if (within(pause,defer) and not has(r'(?:no|omit|without|avoid|skip|disable) (?:a |the |any )?(?:save|return|pause|finish|complete|resume)|(?:watch|read|pay|buy|book|deliver|ship) later',text)) or requested(r'(?:remember|save|keep|restore)s? (?:where|how far) (?:the |an? |each )?(?:applicant|respondent|participant|user|visitor|they|i|we|you) (?:got|stopped|paused|left off|reached)|(?:restores?|remembers?|keeps?|saves?) (?:the |my |their |your |our )?(?:place|position|unfinished answers|current step|incomplete responses)'):

   include('reentry')

 if scene:

  if requested(r'(?:selectable|pickable|interactive|tappable) (?:components?|parts?|objects?|meshes|faces?|nodes?)') or related(r'(?:sidebar|parts list|component list|outliner|tree view)',r'(?:matching|corresponding|selected|highlighted) (?:part|mesh|component|object)|(?:lights? up|highlights?|selects?) (?:the |its |a )?(?:mesh|part|component|object)'):

   include('picking')



 if requested(r'dms? (?:window|pane|inbox|composer|chat|thread|drawer)|threaded inbox') and has(r'repl(?:y|ies)|direct|two.person|conversation|send|private|team|staff|composer|threaded',text):

  include('chat')

 if not has(r'(?:report|chart|graph|dashboard) (?:about|on|of|showing) (?:how often|how frequently|the frequency)',text) and has(r'writing (?:workspace|app)|notebook|editor|journal|composer|word processor|document|manuscript',text) and requested(r'sav(?:es?|ing) (?:changes |notes |work )?while (?:i|you|users?|we) type|(?:keeps?|retains?|preserves?) (?:unfinished|pending|unsaved) (?:work|edits|changes|text) (?:between visits|on reload|after closing)'):

  include('edits')

 if has(r'draft|manuscript|writing|document|editor|publisher|proofread\w*',text) and requested(r'(?:accepts?|rejects?)(?: or (?:accepts?|rejects?))? (?:the |each )?suggested (?:wording|text|revision|edit|change)s?'):

  include('reviewedits')

 if scene:

  if requested(r'clickable (?:parts?|components?|objects?|meshes)|(?:tap|pick|click|select) (?:individual|distinct|separate) (?:parts?|components?|meshes|objects?)'):include('picking')

  if requested(r'(?:scene|assembly|component|model|object) hierarchy') and has(r'visibility|hide|show|expand|collapse|select|isolate',text):include('selectiontree')

  if requested(r'fit[- ]to[- ](?:view|screen|viewport)'):include('framing')



 revisions=r'(?:suggested|proposed|tracked|editorial) (?:revisions?|edits?|wording|changes?|corrections?)'

 decision=r'(?:accept|reject|dismiss|decline|keep)(?:s|ing)?|approv(?:e|es|ing)'

 if has(PROSE+r'|editor|documents?|legal drafting|bilingual|translation|translator',text) and requested(revisions) and requested(decision) and (related(revisions,decision) or has(revisions+r'(?: [^.;!?]{1,28})?[.!?] (?:authors?|editors?|reviewers?|users?|(?:the )?translator) (?:can |may )?(?:'+decision+r')',text)):

  include('reviewedits')



PROSE=r'thes(?:is|es)|dissertations?|books?|transcripts?|manuscripts?|essays?|prose|paragraphs?|abstracts?|writing app|copy desk|word processor|draft text|chapters?|liner notes|articles?|wording|sentences?|textbooks?|screenplays?|headlines?|translat(?:ion|or)s?'

def plan(prompt,entries=None,*,matched=None):

 text=re.split(r'(?im)^\s*(?:final task|user request)\s*:?\s*$',prompt)[-1]

 text=re.sub(chr(96)*3+r'[\s\S]*?'+chr(96)*3,' ',text)

 text=re.split(r'(?i)<!doctype|<main\b|<script\b|'+chr(96)*3,text,1)[0][:7000]

 text=' '.join(re.sub('<[^>]+>',' ',text).lower().replace('’',"'").replace('â€™',"'").split())

 if has(r'(?:unit|integration|snapshot) tests?',text) and not has(r'and (?:build|fix|implement) (?:the )?(?:app|ui|component)',text):return [],'',False,[]

 text=editorial_action(text)
 # Only exclude the exact declined or external chat feature, preserving any
 # independent conversation and 3D editing requirements in the same request.
 if has(r'3[- ]?d|webgl|three.dimensional',text):
  text=re.sub(r'\b(?:omit|exclude|skip|disable|without|no|do not (?:include|add)) (?:(?:the|a|any|live|built.in|team|group|integrated) ){0,3}(?:chat|messaging)(?: (?:or|and) (?:chat|messaging))?(?: (?:features?|panels?|tools?|windows?|at all|functionality))?(?=$|[.,;!?]| (?:and|or|but|please|in this)\b)',' ',text)
  text=re.sub(r'\bchat (?:icons?|links?|buttons?) (?:that )?(?:link(?:ing|s)?|point(?:ing|s)?|redirect(?:ing|s)?) to (?:an? |the )?(?:external |help |support ){1,3}(?:pages?|sites?|urls?|portals?)\b','support link',text)

 # An offline toggle does not ask for workspace switching.
 text=re.sub(r'\b(?:a |the )?(?:switch|toggle) for offline mode\b','offline switch',text)
 # A browser store used as the only backend still describes a local UI.

 text=re.sub(r'\b(?:local ?storage|session ?storage|indexeddb|browser storage) (?:as|for) (?:(?:the|its|a|our) )?(?:(?:only|simulated|mock|local|in-browser) ){0,2}backend\b','browser storage',text)

 text=re.sub(r'\b(?:without|no|omit|skip|avoid|exclude) (?:a |the |any )?(?:network|connectivity|connection) (?:switch|toggle)\b',' ',text)

 if has(r'museums?|exhibits?|exhibitions?|curators?|artifacts?|artworks?',text):
  text=re.sub(r'\bgallery (?=location|address|number|wing|floor|room)','museum ',text)
  if has(r'3d|three.dimensional',text) and has(r'floor|hall|room|walls?',text) and has(r'drag|reposition|place',text):
   # A physical venue may still contain a separately requested photo gallery.
   text=re.sub(r'\b(?:art|exhibition) gallery(?=[.,;!?]|$| (?:with|where|hall|space|layout|measures|in|of size)\b)','exhibition venue',text)

 if has(r'static (?:infographic|graphic|image|picture|illustration|diagram)',text):return [],'',False,[]

 # Scope editing to a product user. Keep direct copywriting exclusions intact.
 if has(r'chat|messaging',text) and not has(r'shell|powershell|python|cli|bash|command.line|automatically|generate|copywriting',text):
  text=re.sub(r'\b((?:build|create|make|design|implement) (?:an? |the )?(?:(?:web|interactive|online|collaborative) )?(?:tool|app|workspace|website) (?:to|where (?:users|writers|authors) can) )(?:write|draft|edit|revise) (?:an? |the )?(script|essay)(?= and (?:chat|message)\b)',r'\1use a \2 editor',text)


 if has(r'(?:finish|make|build|create|implement|design) [^.!?]{0,75}(?:article|manuscript|document|text) editor',text):

  text=re.sub(r'\b((?:writers|authors|users|editors|people) (?:can |to )?)edit (?:the |an )?article\b',r'\1revise the text',text)

  text=re.sub(r'\bread-only (?:project|workspace|sandbox)\b','',text)

 # A role editing an article within a requested app is different from an article-writing request.
 if has(r'(?:make|build|design|create|implement) [^.!?]{0,75}(?:app|workspace|newsroom|desk|editor|site|tool)',text):
  text=re.sub(r'\b((?:editors?|authors?|writers?|users?|people) can )(?:edit|write|draft|update) ((?:the |an? )?article)(?= (?:and|while) (?:chat|message)\b)',r'\1revise \2',text)
 if local_prose_target(text) and has(r'(?:make|build|design|create|implement) [^.!?]{0,75}(?:app|workspace|newsroom|desk|editor|site|tool)',text):
  # Avoid the content-generation exclusion only for an explicit in-app editing action.
  text=re.sub(r'\b((?:editors?|authors?|writers?|users?|people) can )(?:edit|write|draft|update|revise) (?:the |an? )?'+LOCAL_PROSE+r'(?= (?:and|while) (?:chat|message)\b)',r'\1revise the document',text)
 # Disambiguate a person as recipient and an editable record as a single item.
 if has(r'(?:make|build|design|create|implement) (?:a |an |the )?(?:[\w-]+ ){0,3}(?:app|workspace|newsroom|journal|desk|planner|editor)',text):
  text=re.sub(r'\band message (?:the |my |our )?(?:other |fellow )?(?:hikers|volunteers|travelers|riders|collaborators|members|participants|authors|reviewers|contributors|teammates|editors|organizers|students|colleagues)\b','and chat with teammates',text)
  text=re.sub(r'\bedit (?:the )?article (?:text|body) and chat\b','revise the article and chat',text)

 # A single named batch is a record. Keep separate bulk verbs and selected-row actions.
 text=re.sub(r'\b(?:for|in) each batch (?=edit (?:the )?(?:name|title|quantity|instructions|notes)\b)(?![^.!?]{0,80}\bselected\b)','for each record ',text)
 if prose_list(text):
  text=re.sub(r'\b(?:and |then )?message (?:the|their|a|an|our|my) (?:curator|supervisor|chair|manager|producer|coordinator|reviewer)\b','and chat with a colleague',text)
  text=re.sub(r'\breorders (?=(?:the )?(?:agenda items|scenes|segments|panels|tracks|chapters|slides)\b)','reorder ',text)
 if not intent(text):return [],'',False,[]

 # Suppress only the noninteractive noun, leaving separate composers intact.

 text=re.sub(r'\bmessenger(?=[ -](?:bags?|satchels?)\b)','shoulder',text)

 text=re.sub(r'\b(?:chat|messaging)(?= (?:volume|analytics|statistics|metrics|transcripts?|notification (?:sounds?|preferences?|settings?))\b)','',text)

 # Product descriptions and reporting tasks do not imply the pictured workflow.

 # Remove the described product only. Other page controls still need checks.

 text=re.sub(r'\b(?:(?:marketing|sales|landing|promo|promotional) (?:page|site|website|web ?page) (?:for|about|advertising|promoting)|(?:screen ?shots?|photographs?|still images?) of)\s+[^,.;!?]*?(?=\s+(?:with|including|plus|and (?:add|include|build|implement|wire|embed))\b|[,.;!?]|$)',' ',text)

 if has(r'(?:analytics|reporting|annual|monthly|weekly) (?:screen|report|dashboard|chart)|(?:chart|report) (?:on|about|of)',text) and has(r'autosave (?:usage|adoption|errors?|failures?|statistics)',text):

  text=text.replace('autosave ','')

 text=re.sub(r'\bversion history (?=(?:of|for) (?:a |the )?(?:downloadable |released )?(?:software|package|plugin|driver)\b)','release list ',text)

 text=re.sub(r'\b(?:without|no|omit|exclude|disable|avoid|skip|do not add) (?:a |the |any )?(?:direct messaging|private messaging|dms|chat widget|chat composer)\b',' ',text)

 text=re.sub(r'\bthree[ -]dimensional\b','3d',text)

 scene=bool(has(r'3[- ]?d|webgl|three\.js|orbit controls|model viewer|scene graph|cad (?:viewer|viewport|workspace|assembly|browser(?= (?:with|showing|for) (?:a |an |the )?(?:linked )?(?:parts (?:tree|hierarchy)|assembly|models?)))|mesh viewer|assembly viewer|viewcube',text))

 if has(r'model',text) and has(r'inspect\w*|assembly|rendered',text) and has(r'parts?|pieces?|components?',text) and has(r'click|tap|pick|select',text):

  scene=True

 if has(r'assembly (?:inspection|inspector|explorer|viewport|view)|assembly',text) and has(r'viewport|3d view',text) and has(r'parts?|components?|pieces?',text):

  scene=True

 hits=[]

 catalog=library() if entries is None else list(entries)


 for e in catalog:

  ms=list(re.finditer(r'\b(?:'+e['pattern']+r')\b',delivery_scope(text) if e['id']=='outbox' else text))

  if e['id'] in SCOPED_ACTIONS or e['id'] in {'arrival','search','submit','validation','empty'}:
   ms=[m for m in ms if not re.search(r"\b(?:no|without|omit|exclude|disable|skip|remove|avoid|do not (?:add|include)|don.t add) (?:an? |the |any )?(?:(?:[\w-]+ ){1,3}(?:or|and) )?$",text[:m.start()])]
   if e['id'] in SCOPED_ACTIONS:
    # Exclude descriptions and measured activity, retaining separate feature requests.
    ms=[m for m in ms if not (
       re.match(r' (?:logs?|metrics|analytics|accuracy|rates?|statistics|reports?|charts?|icons?|illustrations?|counts?|usage|polic(?:y|ies)|schema|audit|documentation|checklist|dashboard)\b',text[m.end():]) or
       re.search(r'\b(?:count|number|chart|report|analytics|metrics|dashboard|summary|graph|diagram|article|lesson|icons?|photo|screenshot|examples?) (?:of|for|on|about) (?:the |a )?(?:(?!(?:and|with|add|include|plus) )[\w-]+ ){0,3}$',text[:m.start()]))]
   if e['id']=='voice':
    ms=[m for m in ms if not re.search(r'\blist of (?:the )?$',text[:m.start()])]
   if e['id']=='preview' and not has(r'apply|change|configure|paper size|page breaks?|print settings|live preview|preview controls',text):
    ms=[m for m in ms if not re.search(r'\b(?:illustrated|read.only|static|sample) $',text[:m.start()])]
   if e['id']=='transfer':
    ms=[m for m in ms if not (m[0]=='transfer list' and (
        re.search(r'\b(?:files?|banking|bank|money|cash|funds?|payments?|wire|transactions?|data|downloads?|uploads?|recent) $',text[:m.start()]) or
        re.match(r' (?:of (?:files|transactions|payments)|with (?:upload|download|transaction) )',text[m.end():])))]
   if e['id']=='search':
    ms=[m for m in ms if not (re.match(r' (?:usage|metrics|analytics|adoption|statistics|reports?|logs?|api|index|icons?)\b',text[m.end():])
       or re.search(r'\b(?:chart|graph|report|summary|analytics|article|diagram) (?:of|for|on|about) (?:the )?$',text[:m.start()]))]
   if e['id']=='handoff':
    support=has(r'chat ?bot|chat|help ?desk|(?:customer|live|contact|to) support|support (?:page|team|portal|app|desk|inbox|widget|chat|button)|virtual assistant|help cent(?:er|re)',text)
    ms=[m for m in ms if not (m[0].startswith(('ask for ','talk to ','speak to ','speak with ')) and
        (not support or re.search(r'\b(?:no|without|omit|exclude|skip) (?:an? |the )?(?:option|way|button|link) to $',text[:m.start()])))]
   if e['id']=='arrival':
    if has(r'bookmark manager|browser extension|(?:import|export|list|organize|clean up|delete) (?:my |the )?(?:old|legacy) bookmarks',text):
     ms=[m for m in ms if not m[0].endswith('bookmarks')]
    if has(r'recipes?|ingredients?|toasted|topping|breaded',text) and not has(r'navigation|trail|hierarchy|header|recipe (?:site|website|page)',text):
     ms=[m for m in ms if not m[0].startswith('breadcrumb')]
    ms=[m for m in ms if not re.match(r' (?:recipes?|ingredients?|topping|schema|json-ld|structured data|analytics|tracker|tracking|metrics|report|clicks)\b',text[m.end():])]
   if e['id'] in {'submit','validation'}:
    # Reporting on forms is separate from collecting input.
    ms=[m for m in ms if not ((e['id']=='validation' or 'form' in m[0]) and (
       re.match(r' (?:submission )?(?:metrics|charts?|analytics|statistics|reports?|dashboard|count|volume|conversion rate)\b',text[m.end():]) or
       re.search(r'\b(?:count|number|chart|report|analytics|metrics|dashboard|summary) (?:of|for|on) (?:the |a )?(?:[\w-]+ ){0,3}$',text[:m.start()]))) ]


  if e['id'] in {'edits','readstate','identity','reading','historyscope','manipulation','productdetail','consent','charts','cellcontext','linkscope','observations','forecast','panelcompare','insight','correction','forwarding','outbox','reviewedits','versions','reentry','picking','framing'}:

   ms=[m for m in ms if not re.search(r'\b(?:no|without|omit|exclude|disable|skip|do not add|don.t add) (?:an? |the |any )?$',text[:m.start()])]

  if e['id'] in {'picking','framing','selectiontree'} and not scene:continue

  if e['id']=='manipulation' and not scene:ms=[m for m in ms if 'camera controls' not in m[0] and m[0]!='camera control']

  if e['id']=='snapshots' and has(r'virtual machine|database|backup server|unit tests?|test snapshots?|visual regression|cloud storage console|infrastructure|disk image|volume snapshot|cluster',text):continue

  if e['id']=='picking':

   ms=[m for m in ms if not re.match(r' (?:a |the |an )?(?:colou?rs?|file|date|font|theme|avatar|background|name|sound|image|size|language|time)\b',text[m.end():])]

  if e['id'] in {'dispatch','findmessage','snapshots','selectiontree'}:

   ms=[m for m in ms if not re.search(r'\b(?:no|without|omit|exclude|disable|skip|do not add|don.t add) (?:an? |the |any )?(?:(?:[\w-]+ ){1,4}(?:or|and) (?:a |the )?)?$',text[:m.start()])]

  if e['id'] in {'framing','picking','correction','outbox','forwarding','reentry','reviewedits','versions'}:

   ms=[m for m in ms if not re.search(r'\b(?:without|omit|skip|exclude|no) (?:an? |the |any )?(?:[\w-]+ ){1,4}(?:or|and) (?:an? |the |any )?$',text[:m.start()])]

  if e['id']=='reviewedits' and has(r'music|playlist|shuffle|analytics pipeline|tracking pixel',text):continue

  if e['id']=='outbox' and has(r'delivery (?:costs?|pricing|fees?)',text):continue

  if e['id']=='reentry':

   ms=[m for m in ms if not re.match(r'(?:after|across|on) |(?:finish|complete|resume) .*later',m[0]) or has(r'drafts?|sessions?|editors?|checkout|progress|forms?|applications?|wizard|work|unsaved|input|lost|loses?|disappear\w*|unfinished|resume|place|survey|questionnaire|documents?|editing|step',text)]

  if e['id'] in {'dispatch','findmessage'} and has(r'event bus|message broker|email inbox|mail client|email messages|message bus|dead.letter queue|error messages?|kafka|rabbitmq',text) and not has(r'chat|messenger|conversation',text):continue

  if ms:hits.append((-len(ms),ms[0].start(),-len(ms[0][0]),e['id'],e['text']))

 # Infer related behaviors only in the relevant domain, after intent filtering.

 indexed={e['id']:e for e in catalog}

 def include(key):

  if key in indexed and not any(h[3]==key for h in hits):

   hits.append((-1,len(text),0,key,indexed[key]['text']))

 if has(r'catalog(?:ue)?|store|shop|storefront|product(?:s| list| grid| page)?|clothing|marketplace',text):
  # A color filter in an image editor is unrelated to catalog navigation.
  for m in re.finditer(r'\b(?:(?:colou?r|fit|fabric|size|category) filters?|filters? (?:by|for) (?:colou?r|fit|fabric|size|category))\b',text):
   if not (re.search(r'\b(?:no|without|skip|omit|exclude|avoid|disable|remove|do not add) (?:the |any |a )?$',text[:m.start()])
           or re.match(r' (?:usage|metrics|analytics|statistics|reports?|icons?)\b',text[m.end():])):
    include('facets')
    break

 contextual(text,scene,include)
 if scene and angular_edit(text) and not has(r'static preview|view.only model|read.only scene',text):include('manipulation')

 if has(r'(?:fix|repair|improve) (?:the )?search (?:on|in|for)',text) and has(r'website|site|page|web app',text):include('search')

 # Combine an interaction surface with an action before suggesting stateful behavior.

 readonly=has(r'read[ -]?only|view[ -]?only|static preview',text)

 if scene and has(r'(?:room|floor plan|layout|stage|exhibition|furniture|interior) (?:planner|designer|editor)|camera orbit',text):

  include('media')

 if scene and not readonly and not has(r'(?:without|no|disable|avoid|omit) (?:any )?(?:object |part )?(?:movement|dragging|manipulation|repositioning)',text):

  # A constrained physical surface can identify draggable scene content without a noun list.

  if has(r'drag (?:the |a |an )?(?:model|scene|object) to (?:rotate|pan|orbit) (?:the )?(?:view|camera)',text):
   text=re.sub(r'\bdrag (?:the |a |an )?(?:model|scene|object) to (?:rotate|pan|orbit) (?:the )?(?:view|camera)\b','orbit the camera',text)
  # Only treat board pieces as scene content when a physical board is explicit.
  if has(r'(?:tabletop|board game|game board)',text) and has(r'(?:move|drag|place) (?:the )?(?:tokens?|pawns?) (?:around|across|on|onto) (?:the )?board',text) and not has(r'(?:no|never|automatically|not|cannot|without|avoid|disable|do not) (?:\w+ ){0,3}(?:move|drag|place)',text):
   include('manipulation')
   include('media')
  spatial=r'(?:drag(?:ging)? (?:the )?(?:artwork|exhibits?|paintings?) (?:around|across|within|inside)(?![^.!?]{0,65}(?:gallery of|thumbnails?|carousel|reorder|photo gallery|image gallery))(?= (?:the |a |an )?(?:museum |art |exhibition |sculpture |[0-9.]+ (?:by|x) [0-9.]+ (?:metres?|meters?|m) )?gallery)|drag(?:ging)? (?:the )?[a-z-]+ around(?=[^.!?]{0,65}(?:positions?|coordinates?))|'+r'(?:drag(?:ging)?|reposition(?:ing)?) (?:[a-z-]+ ){1,5}(?:around|across|along|on|onto|within|over) (?:the |a |an )?(?:[a-z-]+ ){0,2}(?:stage|floor|ground|terrain|platform|deck|pitch|grass|tabletop|workbench|grid|ground plane|hall))'

  exclude=r'(?:cameras?|view(?:port)?|orbit|pan|background|empty space|cursor|pointer|mouse|fingers?|canvas|screens?|sliders?|handles?|labels?|scrollbar|chat panels?|chat windows?|timeline|maps?|cards?|tracks?|icons?|badges?|windows?|to (?:orbit|pan|rotate|zoom))'

  for drag in re.finditer(r'\b'+spatial+r'\b',text):

   context=text[max(0,drag.start()-55):drag.start()]

   if has(exclude,drag[0]) or re.search(r'\b(?:no|never|not|cannot|can.t|without|disable|avoid|omit|prevent|automatically|don.t|disallow|exclude|unable to)\b[^.,;]{0,48}$',context):continue

   include('manipulation')

   include('media')

  moving=r'(?:slide|sliding|drop|drag(?:ging)?|move|moving|place|reposition|arrange|rearrange|translate|rotate)'

  objects=r'(?:set pieces?|tents?|(?:exhibit )?displays?(?= by dragging)|cabinets?|shelf|shelves|drawers?|counters?|sofas?|desks?|chairs?|furniture|lights?|props?|objects?|pieces?|parts?|plinths?|blocks?|fixtures?|models?|items?|boxes|cubes?|meshes|sculptures?|seats?|tables?)'

  actors=r'(?:users?|visitors?|artists?|designers?|people|staff|directors?|players?|crews?|shoppers?|editors?|you)'

  passive=objects+r' (?:can be|may be|is|are) (?:dragged|moved|repositioned|rearranged|rotated|slid|placed)'

  direct=r'(?:(?:draggable|movable|repositionable) |(?:'+actors+r' (?:slides|drags|moves|repositions|rearranges|rotates) |'+moving+r' each of )(?:the |a |an |selected ){0,2})'+objects

  automatic=r'(?:automatically|by (?:a |the )?(?:script|timer|system)|on load|without user input)'

  if has(automatic,text) and not has(actors+r' (?:can |may )?'+moving,text):

   passive=r'(?!)'

  if has(passive+'|'+direct,text) and not has(r'(?:without|no|cannot|can.t|omit|avoid|exclude|disable|never|not) (?:any )?(?:'+direct+'|'+passive+')',text):

   include('manipulation')

   include('media')

  if has(moving+r' (?:the |a |an |my |these |selected |individual |each |one |two |three |some |small |large ){0,4}'+objects,text) and not has(r'(?:without|do not|does not|no|disable|skip|cannot|can.t) (?:let (?:users|visitors|shoppers|people) )?'+moving,text):

   include('manipulation')

   include('media')

 if not readonly and not has(r'(?:no|without|disable|exclude) (?:any )?(?:writing|editing|drafting|composing)',text) and has(r'(?:journal|notebook|diary|logbook)s?',text) and has(r'(?:write|writing|compose|composing|edit|editing|record|recording|save|add|keep|continue|draft|drafting|resume) (?:my |a |the |daily |short |new |their |your |private |personal |own ){0,3}(?:entries|entry|notes?|stories|chapters?|drafts?|pages?)|(?:journal|diary|logbook) for (?:short |daily |personal )?entries',text):

  include('editor')

  include('reentry')

 if not readonly and has(r'(?:manuscript|document|text|prose|article|recipe) editor|word processor',text) and has(r'(?:proposed|suggested) (?:edits?|replacements?|changes?)',text) and not has(r'(?:no|without|skip|omit) (?:proposed|suggested) (?:edits?|changes?|replacements?)',text):

  include('reviewedits')

 if has(r'chat|messaging|messenger|conversation',text) and has(r'(?:network|connectivity|connection) (?:switch|toggle)|messages? (?:wait|queue) until (?:the )?(?:signal|network|connection) (?:comes back|returns)',text) and not has(r'(?:no|without|disable|exclude) (?:an? )?(?:offline (?:sending|mode)|outbox)|(?:remove|disable|drop) (?:the )?(?:network|connection|connectivity) (?:toggle|switch)|only online sending|online.only',text):

  include('outbox')

 # Feature words can describe the object being edited, proposed text or an input assistant.

 decision_input=r'autocomplete|typeahead|combobox|(?:search|query|address|recipient|mention) suggestions?|suggested (?:queries|addresses|recipients|mentions)'

 prose=has(PROSE+r'|documents?|contracts?|editorial|proofread\w*|copyedit\w*|legal drafting|bilingual|drafting|writing|story|essay|journal|copy editor|editorial',text)

 nontext=scene or has(r'cad|geometry|floor planner|furniture positions?|object placement',text) or has(r'(?:level|map|route|scene|layout|image|photo|video|sound|animation|audio|spreadsheet|schedule|pricing|budget|palette|theme|product|asset|graph|workflow|diagram) editor|price lists?|pricing|prices?|object placement|playlist|budgets?',text)

 # A qualified editor name alone does not identify tracked text.

 qualified=has(r'(?:a|an|the) (?:[\w-]+ ){1,3}editor',text)

 prose=prose or has(r'text|copy|writing|stories|newsroom|screenplay|lyrics|notes|letters?|essay|papers?|paragraphs?|reword|spelling|grammar|corrections?|typos?|editorial|proofreading|suggesting mode|track(?:ed)? changes',text)

 broad=has(r'(?:(?:proposed|suggested) (?:changes?|revisions?))',text) and not has(r'collaborative editor|rich[- ]text|word processing|content editor|reviewer suggestions?|review mode',text)

 if (nontext or (qualified and broad)) and not prose:

  hits=[h for h in hits if h[3]!='reviewedits']

 # Keep coordinated negations local to the same clause.

 negative=r'\b(?:no|without|omit|exclude|disable|avoid|skip|do not (?:include|add|show|offer|provide)|don.t (?:include|add|show|offer|provide)) (?:an? |the |any )?(?:(?:[\w-]+ ){1,4}(?:and|or) (?:an? |the )?)?(?:'+decision_input+r')\b'

 positive=re.sub(negative,' ',text)

 completion=has(decision_input,positive)

 if completion and has(r'suggested (?:queries|addresses|recipients|mentions)',positive) and has(r'while typing|as (?:i|you|the user|users?) types?|search (?:box|field)|typeahead',positive):

  include('suggestions')

 if not completion and (has(r'(?:book|movie|film|track|playlist|reading|music|product|travel) suggestions?',text) or positive!=text):

  hits=[h for h in hits if h[3]!='suggestions']



 if has(r'(?:edit|change|remove|delete|correct) (?:a |the )?message (?:shown|displayed|above|below|under|beside|on the|in the header)|(?:system|error|validation|welcome|success|warning|confirmation) message (?:copy|wording|text)',text):

  hits=[h for h in hits if h[3]!='correction']

 if has(r'event bus|message broker|message bus|service bus|queue depth|dead.letter queue|pub.sub|kafka|rabbitmq',text) and not has(r'chat|group messages|team inbox|conversations?|messenger|direct messages',text):

  hits=[h for h in hits if h[3] not in {'chat','outbox','correction','forwarding'}]

 if has(r'collaboration tab',text) and has(r'document editor|manuscript editor|word processor',text) and not has(r'(?:no|without|skip|disable|omit) (?:a |the )?collaboration tab',text):

  include('reviewedits')

 # Require a writing surface, not a download page for older software.

 if has(r'(?:article|manuscript|recipe|document|text|prose|chapter|story) editor|word processor',text):

  if not readonly and has(r'article editor',text):include('editor')

  if has(r'(?:previous|prior|past|older|earlier) versions?',text) and not has(r'(?:no|without|disable|omit|remove|exclude) (?:any )?(?:previous|prior|past|older|earlier) versions?',text):

   include('versions')

 # Waiting for network access differs from waiting for moderation or a reply.

 pending=r'(?:(?:holds?|queues?) (?:replies|messages?|posts?) (?:until|till|for)|(?:replies|messages?|posts?) (?:can |should |must |will )?(?:wait|queue|stay queued|remain pending|are held) (?:until|for|till))'

 restored=r'(?:(?:has|have) (?:service|signal|coverage|reception) again|(?:regain|get|gets|regains|recover|recovers) (?:a |the )?(?:signal|reception|connectivity|service|coverage)|(?:network|connectivity|connection|signal|coverage|reception|service) (?:is back|returns?|comes back))'

 if has(r'chat|messengers?|messaging|conversations?|direct messages?|message inbox',text) and has(pending+r'\b[^.;!?]{0,52}\b'+restored,text) and not has(r'(?:no|without|disable|omit) (?:an? )?(?:offline sending|outbox)|online.only',text):

  include('outbox')

 if has(r'(?:never|does not|do not|cannot|can.t) (?:queue|queues|hold|holds) (?:any )?(?:messages?|replies|sends?)',text):

  hits=[h for h in hits if h[3]!='outbox']

 if has(r'(?:omits?|excludes?|without|no) (?:all |any )?(?:previous|prior|older|earlier|past) versions?',text) and not has(r'(?:show|keep|view|browse) (?:a )?revision history',text):

  hits=[h for h in hits if h[3]!='versions']

 active={h[3] for h in hits}

 if 'dispatch' in active:

  include('chat')

  include('outcome')

 if 'findmessage' in active:

  include('chat')

  include('search')

 if 'selectiontree' in active:

  include('media')

  include('picking')

 if scene and has(r'(?:no|without|disable|omit|exclude) (?:object |part )?picking',text):

  hits=[h for h in hits if h[3]!='picking']

 if has(r'(?:no|without|omit|exclude) (?:reviewer|translator|editorial) suggestions?',text) and not completion:

  hits=[h for h in hits if h[3]!='suggestions']

 if 'snapshots' in active:

  include('versions')

  if has(r'recover|recovery|restore',text):include('reentry')

 if 'reviewedits' in active and not completion:

  hits=[h for h in hits if h[3]!='suggestions']

 if active & {'correction','forwarding','outbox'}:

  include('chat')

  if not has(r'form|document|autosave|unsaved changes',text):

   hits=[h for h in hits if h[3]!='edits']

 if active & {'framing','picking'}:include('media')

 if 'edits' in active and not readonly and has(r'writing (?:app|workspace)',text) and not has(r'analytics|usage report|marketing|landing page|statistics|dashboard',text):

  include('editor')

 if active & {'reviewedits','versions'} and has(r'documents?|manuscripts?|editor|writing|prose|paragraphs?',text):include('editor')

 # An empty-state illustration is different from clearing a live basket.
 basket=r'(?:(?:the|my|their|your|a|entire|whole|shopping) ){0,4}(?:cart|basket)'
 clear_basket=has(r'(?:(?:clear(?:ing)?|empty(?:ing)?|reset(?:ting)?|wip(?:e|ing)) (?:out )?|(?:remove|delete) (?:everything|all (?:items|products|lines)) (?:in|from) )'+basket,text)
 passive_basket=has(r'(?:empty|clear) (?:cart|basket) (?:illustration|artwork|icon|copy|message|placeholder|screen|state|page|badge)|(?:already|an) empty (?:cart|basket)(?! (?:button|action|control|option|feature|command|link))|(?:remove|hide|rename|restyle|disable) (?:the )?(?:empty|clear) (?:cart|basket) (?:button|action)',text)
 if clear_basket and not passive_basket and not has(r'(?:without|omit|skip|disable|do not|no) (?:an? |the )?(?:empty|clear|clearing|emptying|reset) '+basket,text):
  include('checkout')
  include('undo')

 if has(r'cart|basket|checkout',text) and has(r'removals?|deletions?|(?:remove|delete) (?:actions?|controls?|buttons?)|(?:remove|delete) (?:an? |the )?(?:items?|products?|lines?|entries)|decrement|quantity (?:changes?|controls?|updates?|adjustments?)|change quantities|edit quantities|adjust quantities',text):

  if not has(r'(?:remove|delete) (?:the )?(?:cart|basket|checkout) (?:icon|badge|link|button)|(?:no|without|disable) (?:item )?removal',text):

   include('checkout')

   include('undo')

 if has(r'(?:batch|bulk) processing',text) and not has(r'selected (?:rows?|orders?|tickets?|items?|records?)|bulk (?:actions?|changes?|updates?)',text):

  if has(r'(?:overnight|scheduled|background) jobs?|processing (?:status|logs?|monitor|progress|history)|pipeline',text):

   hits=[x for x in hits if x[3]!='bulk']

 if has(r'(?:no|without|disable|omit|exclude) (?:an? )?undo',text):

  hits=[x for x in hits if x[3]!='undo']

 if has(r'(?:no|without|disable|omit|exclude) (?:any )?(?:bulk|batch|mass) ',text):

  hits=[x for x in hits if x[3]!='bulk']

 if has('(?:edits? to|change) (?:the )?(?:colou?rs?|spacing|layout|typography)',text):hits=[x for x in hits if x[3]!='edits']

 # A selection task can exist without a bulk mutation. Preserve single-select widgets.
 row_pick=has(r'selectable rows|row checkboxes|row selection|select (?:a )?range of rows|select rows|checkbox selection',text)
 if row_pick and has(r'tables?|grids?|rows|row checkboxes|row selection',text) and not has(r'single[ -](?:select|selection|row)|one row at a time|radio buttons?|read[ -]only|(?:no|without|omit|disable|remove|exclude) (?:any )?(?:row selection|row checkboxes|selectable rows|checkbox selection|bulk actions?)',text):
  include('bulk')
 if has(r'(?:count|number|summary|report) of selected rows',text) and not has(r'bulk|select rows|row checkboxes|selectable rows|change selected rows',text) and has(r'read[ -]only|report|metric|analytics|chart',text):
  hits=[x for x in hits if x[3]!='bulk']

 if not hits and not has('interactive|web ui|frontend|web app|website|user interface',text):return [],'',False,[]

 worklist=any(x[3]=='bulk' for x in hits)

 if worklist and not has(r'wide|responsive|grouped headers|scrollable|multi.level',text):

  hits=[x for x in hits if x[3]!='cellcontext']

 priority={k:2 for k in ['correction', 'forwarding', 'outbox', 'reviewedits', 'versions', 'reentry', 'picking', 'framing']}

 priority.update({'bulk':0,'undo':1,'checkout':2,'navigation':3})

 if worklist or any(x[3]=='undo' for x in hits):

  hits.sort(key=lambda x:(priority.get(x[3],4),x))

 else:

  # Specific analytical work can otherwise be crowded out by broad app nouns.

  specific={'dispatch','findmessage','snapshots','selectiontree','linkscope','observations','forecast','panelcompare','insight','correction','forwarding','outbox','reviewedits','versions','reentry','picking','framing','cellcontext'}

  hits.sort(key=lambda x:(0 if x[3] in specific else 2 if x[3] in {'navigation','charts'} else 1,x))

 detail=[]

 if 'chat' in (h[3] for h in hits):

  if has(r'attachments?|attach|upload|send files?|share files?|file sharing',text):detail.append('--files')

  # Output formatting can mention a reply without requiring threaded chat.
  conversation=re.sub(r'\b(?:(?:a |the |your )?(?:code|html|json|text)[- ]only reply|(?:in|for) (?:your|the) (?:final )?reply|reply (?:only )?(?:with|in) (?:a |one |just )?(?:single )?(?:fenced )?(?:code|html|json|markdown|the file))\b',' ',text)
  if has(r'quoted?|quotations?|threaded|replies|reply',conversation):detail.append('--thread')

 # A gallery can be the physical room containing draggable objects.
 if scene and any(h[3]=='manipulation' for h in hits) and has(r'gallery',text) and object_rows(text):
  room=has(r'(?:floor of|inside|around|across|within|in|through) (?:a |the )?(?:(?:\d+(?:\.\d+)? (?:by|x) \d+(?:\.\d+)? (?:metres?|meters?|m)|museum|sculpture|art|exhibition) )?gallery',text)
  images=has(r'carousel|slideshow|lightbox|thumbnails?|(?:images?|photos?|pictures?|screenshots?|reference|portfolio|media|video|product|renders?|preview|texture) gallery|gallery (?:of|panel|grid|strip|browser|thumbnails?)|product (?:photos?|images?)|inspect (?:images|photographs|photos)',text)
  if room and not images:
   hits=[h for h in hits if h[3]!='gallery']

 if scene and object_rows(text) and {'selectiontree','manipulation','media'}<={h[3] for h in hits}:
  hits.sort(key=lambda h:h[3]=='media')
 if matched is not None:matched.update(h[3] for h in hits)
 ids,body=render([h[3] for h in hits],scene,indexed,detail)

 return ids,body,scene,detail



def select(prompt,entries=None):

 return plan(prompt,entries)[:2]



def render(keys,scene=False,indexed=None,detail=()):

 if indexed is None:indexed={e['id']:e for e in library()}

 ordered=[indexed[k] for k in dict.fromkeys(keys)]

 hits=[x for x in ordered if x.get('layer')!='principle']

 extra=[x for x in ordered if x.get('layer')=='principle']

 worklist='bulk' in keys

 body=CORE

 ids=[]

 for card in hits:

  key,rule=card['id'],card['text']

  if len(ids)==4:break

  if len(body)+1+len(rule)<=LIMIT:

   body+='\n'+rule

   ids.append(key)

 if worklist:

  note='Check Back and Forward with real rows. Recover from no matches. Escape clears focused search outside composition.'

  if len(body)+len(note)+1<=LIMIT:body+='\n'+note

 for card in extra:

  key,rule=card['id'],card['text']

  if len(ids)>=4:break

  if len(body)+len(rule)+1<=LIMIT:

   body+='\n'+rule

   ids.append(key)

 # Spend spare space on camera behavior only for interactive 3D.

 if 'media' in ids and scene:

  note='For free 3D inspection, orbit, bound zoom and pan the pivot. Store an immutable initial view per object. Reset camera, target, orientation, zoom, projection and inertia together, preserving model edits. Capture the active pointer. Clear drag on up, cancel, lost capture or blur. Ignore stray moves. Support touch and keyboard. Reuse viewer controls. Recompute aspect and drawing buffer at resize and fullscreen.'

  if len(body)+1+len(note)<=LIMIT:body+=chr(10)+note

 if 'chat' in ids:

  for flag,note in [

   ('--files','Retain actual picked files per draft and use a real picker for attachments.'),

   ('--thread','Preserve reply ID and follow quotes by exact ID with return to the trigger and offset.')]:

   if flag in detail and len(body)+1+len(note)<=LIMIT:body+='\n'+note

 if 'reviewedits' in ids and 'editor' not in ids:

  note='Exclude IME preedit from drafts and undo. Confirm once. Cancel keeps redo.'

  if len(body)+len(note)+1<=LIMIT:body+=chr(10)+note

 # Keep optional details from crowding out other primary actions.

 for key in ids:

  note=indexed[key].get('extra','')

  if note and len(body)+len(note)+1<=LIMIT:body+=chr(10)+note

 hints=[]
 if scene and 'media' in ids:
  hints.append(('If labels float over the scene, measure their full boxes against titles, controls and each other after orbit, zoom and resize. Keep leaders anchored.', 'Check projected label overlap.'))
 if 'manipulation' in ids:
  hints.append(('Resize mid-drag, then test page scroll separately. Hold still, move 1 px, reverse, cancel and release. Compare with fixed width. Rebase the grip or cancel cleanly.', 'Resize/scroll. Move 1 px. No jump.'))
 if 'chat' in ids:
  hints.append(('Close immediately and reopen. Send the recovered draft. Clear only that revision. Keep later edits. Reload persistent history and check for one copy in the right room.', 'Clear sent draft at same revision. Keep later edits.'))
 if 'picking' in ids:
  hints.append(('Keep camera keys. Enable keyboard picking and clearing. Ignore drag releases. Test Home after pan and zoom, target drift and narrow-screen fit.', 'Check keyboard pick, clear and camera recovery.'))
 if 'snapshots' in ids:
  hints.append(('Test Tab out and back. Restore twice, undo once. Offer Undo restore only while it recovers the displaced draft. Update status on edits, undo and redo.', 'Check keyboard exit and one-step restore undo.'))
 if 'editor' in ids or 'edits' in ids:
  hints.append(('Close immediately after the last edit, reopen twice and compare with a delayed close. Only test drafts meant to persist.', 'Close now vs later. Reopen twice.'))
 if 'manipulation' in ids:hints.sort(key=lambda x:'Resize mid-drag' not in x[0])
 for variants in hints:
  for hint in variants:
   if len(body)+1+len(hint)<=LIMIT:
    body+=chr(10)+hint
    break

 if 'chat' in ids:
  for check in (
   'If drafts sync, send from another tab during IME replacement. Commit and cancel separately. Keep focus and the next keystroke. Undo twice then Redo and reopen. Only the new draft should return, even for identical text.',
   'Shared drafts: send elsewhere during IME. Keep focus. Undo/Redo must exclude sent revisions.'):
   if len(body)+1+len(check)<=LIMIT:
    body+=chr(10)+check
    break

 return ids,body



def fallback(ids):

 if 'reviewedits' in ids and ('versions' in ids or 'editor' in ids):

  return 'Undo text and review together. Reopen eligible drafts with decision and typing apart from versions. Exclude IME preedit from saves.'

 # Single, fixed reminder for hosts without local command execution.

 for key,cue in (

  ('manipulation','For object edits, commit once on release. Escape, cancel, lost capture or blur restore pose and preserve redo. Keep camera separate.'),

  ('outbox','Keep IME preedit local. Never sync or queue it. Send unchanged drafts once across tabs. Keep later edits and intentional repeats.'),

  ('reviewedits','Undo the review decision and text together. Keep earlier typing. Exclude IME preedit from saves and undo.'),

  ('editor','Keep native undo. Exclude IME preedit from drafts and history. Confirm once. Cancel keeps redo.'),

  ('reentry','Resume the saved selection on intent. An older tab must never revive finished work.'),

  ('chat','Keep drafts per room and newer typing after send. Keep IME preedit local until confirmed. Never sync or send it.'),

  ('media','Scope F to the viewer. Keep exit reachable and end interrupted drags.'),
  ('voice','Keep partial speech provisional. Cancel must discard late results. Confirm consequential commands.'),
  ('deviceaccess','Test denial and late grants. Keep the task usable and release unused devices on cancel.'),
  ('preview','Preview must leave the source untouched. Ignore older results. Recheck the target before applying.'),
  ('viewmode','Switch views and return. Preserve the selected item and filter even if the order changes.'),
  ('transfer','Move only eligible selected items. Preserve other assignments. Test filtering and reversal.'),
  ('rowactions','Test touch and keyboard access. Reorder the list while an action is open and verify its target.'),
  ('invite','Check role and recipients. An invitation opened under a different account must not silently join.'),
  ('sharing','Check the recipient and a denied viewer. Copying must not silently broaden access.'),
  ('relationship','Keep pending and accepted relationships distinct. Test a late acceptance after cancellation.'),
  ('moderation','Keep report, mute and block separate. Protect the reporter and recheck the target.'),
  ('saveditems','Remove a bookmark. The underlying item and other bookmarks must survive.'),
  ('discount','Check the accepted total before commitment. Ignore a late discount for an older basket.'),
  ('reminders','Complete elsewhere after snoozing. A late alert must not recreate the task.'),
  ('returnpath','Return to the correct item after a detour. Recheck outcome and access without replaying the action.'),
  ('handoff','Check cancellation during transfer. Preserve one case across supported channels and prevent competing replies.'),
  ('personalization','Compare skipped, chosen and cleared preferences after reopening. Keep defaults distinct from user choices.'),
  ('arrival','Open the inner URL in a fresh tab. Identify the item and reach its section without browser history.'),
  ('submit','Test a lost reply after acceptance. Verify the saved result before repeating a consequential action.'),
  ('search','Let query A finish after B. Check the visible scope, count, empty state and rows all match B.')):

  if key in ids:return cue

 return 'Check the primary action and a likely interruption.'



def deferred(msg,script=None):

 ids,_,scene,detail=plan(msg)

 if not ids:return ''

 # Only fixed catalog IDs cross the command boundary. Never echo user input.

 if not all(re.fullmatch('[a-z]+',key) for key in ids):raise ValueError('Invalid topic')

 args=ids+(['--scene'] if scene and 'media' in ids else [])

 if 'chat' in ids:args.extend(detail)

 path=script or '.agents/skills/ux-instinct/scripts/route.py'

 if any(c in path for c in '\n\r"$%!`'):raise ValueError('Use a plain path for the UX Instinct selector')

 return (STAGE+'`python "'+path+'" checks '+' '.join(args)+'`. '

         'If tools fail, apply this when relevant. '+fallback(ids)+' '

         'Keep the focal point, hierarchy and usable alternatives intact.')



def mixed_history(msg,ids):

 # Inline support for prose editing alongside room-scoped messaging.

 topics=set(ids)

 if not topics&{'outbox','chat'} or topics-{'editor','edits','versions','outbox','chat','reentry','preview'}:return False

 text=' '.join(msg.lower().split())

 if has(r'(?:screenshot|mockup|illustration|picture|tour|features?) of (?:a |an |the )?(?:\w+ ){0,2}editor|(?:marketing|promotional|landing) page for|tutorial (?:on|about|explaining)|read.only|preview.only|view.only|cannot edit',text):return False

 if has(r'(?:without|disable|omit|exclude|no|do not (?:include|add|provide)) (?:an? |the )?(?:editor|chat|editing|messages?|autosave|(?:saved |earlier |previous )?versions?|(?:version|revision|edit) history)',text):return False

 version=r'(?:(?:earlier|prior|past|saved|older|previous|old) (?:versions?|revisions?|drafts?)|(?:version|revision|edit|dated) history)'

 noun=r'(?:'+PROSE+r'|texts?|documents?|scripts?|notes?|summaries|summary|running orders?|rundowns?|descriptions?|recipes?|memos?|reports?|copy)'

 action=r'(?:writ(?:e|ing)|revis(?:e|ing)|draft(?:ing)?|edit(?:able|ing)?|take|taking|compose|composing|author(?:ing)?)'

 target=rf'(?:{noun} editor|{action} (?:[\w-]+ ){{0,3}}{noun}|{noun} (?:the |a |an )?(?:\w+ )?can (?:edit|revise))'

 if not has(target,text):return False

 if has(r'(?:do not|never|cannot|can.t) (?:let |allow )?(?:users? |people |them )?(?:to )?restor\w*|(?:preview|view|read|reference) only|for reference only',text):return False

 for v in re.finditer(r'\b'+version+r'\b',text):

  tail=text[v.end():]

  if re.match(r' (?:of |for (?!each |every ))',tail) and not re.match(rf' (?:of|for) (?:(?:the|a|an|each|our|their|my|this) )?(?:[\w-]+ ){{0,2}}{noun}\b',tail):continue

  if has(target,text[max(0,v.start()-115):v.start()]) or has(target,text[v.end():v.end()+80]):return True

 return False







def local_layout_recovery(msg):
 text=' '.join(msg.lower().split())
 if not has(r'standalone|single.file',text) or not has(r'html',text):return ''
 if not has(r'planner|layout (?:editor|tool|designer)|room designer|floor plan editor',text):return ''
 if has(r'session.only|temporary|private|sensitive|shared (?:computer|device|kiosk)|ephemeral|incognito|stateless|in.memory|kiosk|no (?:local |browser |persistent )?(?:storage|saving|autosave|persistence|state)|without (?:local |browser )?(?:storage|saving|persistence)|(?:do not|don.t|never|avoid|disable|skip|forbid|omit) (?:use |using |any |local |browser |persistent )*(?:storage|save|saving|autosave|persist\w*|localstorage)|(?:reset|start fresh|discard|clear) (?:the )?(?:layout |changes |state )?(?:on|after|at) (?:each |every )?(?:load|refresh|reopen|reload)|backend|server|cloud|database|synchroniz\w*|localstorage|indexeddb',text):return ''
 return ' For this standalone planner, if local saving fits, restore committed prop positions on reload. Scope by project. Save on drop, key release/blur, Undo and Redo, never mid-drag. Handle unavailable storage.'


def object_rows(msg):
 # A dining table and a sidebar of controls are not object selectors.
 text=' '.join(msg.lower().split())
 if re.search(r'\b(?:no keyboard|pointer.only|mouse.only|(?:disable|without) (?:the )?(?:keyboard|arrow keys))\b',text):return False
 # Recognize explicit scene selectors without treating every browser or tree as a prop list.
 names=r'(?:objects?|props?|tents?|pieces?|items?|equipment|furniture|parts?|meshes|models?|nodes?)'
 selectors=r'(?:scene (?:tree|hierarchy|outliner)|object (?:browser|tree|hierarchy|outliner)|outliner|(?:layers?|inventory) panel|named rows?|(?:left |right )?pane lists?)'
 for match in re.finditer(rf'\b{selectors}\b',text):
  before=re.split(r'[.;!?]',text[:match.start()])[-1][-80:]
  after=re.split(r'[.;!?]',text[match.end():])[0][:85]
  if re.search(r'\b(?:no|omit|without|read.only|static|non.interactive) (?:[\w-]+ ){0,3}$',before):continue
  if re.search(r'\b(?:read.only|static|non.interactive|tutorial|diagram|screenshot|for (?:sale|purchase)|available for purchase|catalog|camera settings|textures|materials|wall finishes)\b',after):continue
  if match[0].startswith(('scene ','object ')) or (match[0]=='outliner' and has(names,before)) or re.search(rf'\b{names}\b',after) or re.search(rf'\b(?:each|every|per|placed) {names}\b',before):return True

 # Inventory alone can refer to stock. Require placed objects and coordinates.
 for m in re.finditer(r'\binventory\b',text):
  before=re.split(r'[.;!?]',text[:m.start()])[-1][-80:]
  after=re.split(r'[.;!?]',text[m.end():])[0][:100]
  if re.search(r'\b(?:no|omit|without|read.only|static|non.?interactive) (?:[\w-]+ ){0,3}$',before):continue
  # Require a spatial field attached to the inventory, in either word order.
  if re.search(r'\b(?:locked|printable|printed|export.only|catalog|sales?|stock|material|price) (?:[\w-]+ ){0,3}$',before):continue
  after=re.split(r',? (?:then |and (?:also )?(?:let|give|put|add|place|keep|show a |show the camera ))',after)[0]
  if has(r'static|read.only|non.interactive|locked|printable|sales?|prices?|stock|textures?|materials?|orders?|camera|suppliers?|warehouses?|shel(?:f|ves)|gps|geographic|catalog|shop|store locations?|pickup|without|exclude|omit|no|hide|canvas only',after):continue
  things=rf'(?:{names}|scenery|scenic|set (?:pieces?|elements?)|obstacles?|exhibits?|fixtures?|decor)'
  spatial=r'positions?|coordinates?|locations?|x\s*(?:/|and|,)\s*z|xyz'
  if has(things,after) and (has(spatial,after) or re.search(r'\bwhere .{0,30}\b(?:sits?|stands?)\b',after)):return True
  if re.search(rf'\b{things} $',before) and has(spatial,after):return True
  # A measurement unit can separate the coordinate from its inventory.
  unit=r'(?:mm|cm|m|ft|inches|feet|(?:milli|centi)?met(?:res?|ers?))'
  measured=rf'(?: in {unit}| \({unit}\)| \[{unit}\])'
  if re.search(rf'\b(?:{spatial}){measured}(?: of (?:all |the |each |every )?{things})? (?:in|on|inside|within) (?:an? |the )?(?:{things} )?$',before):
   if has(things,before) and not has(r'camera|warehouse|shop|stock|gps|geographic|shelves|shelf|suppliers?|no|not|omit|without|hide|exclude',before) and not has(r'printing|print|colors?|colours?',after):return True
  prefix=re.search(rf'\b(?:{spatial}) (?:in|on|inside|within) (?:an? |the )?(?:{things} )?$',before)
  if prefix and has(things,before) and not has(r'camera|warehouse|shop|stock|gps|geographic',before):return True
 for m in re.finditer(r'\b(?:list|table|sidebar|roster)\b',text):
  before=re.split(r'[.;!?]',text[:m.start()])[-1][-80:]
  after=re.split(r'[.;!?]',text[m.end():])[0][:85]
  if re.search(r'\b(?:no|omit|without|read.only|static|non.interactive) (?:[\w-]+ ){0,3}$',before) or re.match(r' (?:is |must be )?(?:read.only|static|non.interactive)\b',after):continue
  if re.search(r'\b(?:material prices?|camera angles?|keyboard shortcuts?|room presets?|rendering options?) (?:in |on )?(?:a |the )?$',before):continue
  if re.match(r' (?:of |for )?(?:[\w-]+ ){0,2}presets?\b',after):continue
  if m[0]=='table' and re.search(r'\b(?:dining|coffee|work|side|kitchen|conference|pool|picnic|round|wooden|bedside|folding|around|on|under|beside|at|near|below|across) (?:a |the |each )?$',before):continue
  if re.search(r'\b(?:shopping|price|guest|task|to-do|todo|ticket|waiting|paint|color|colour|play|music) $',before):continue
  if re.match(r' (?:of |for |showing |shows |with |lists |contains |displays )?(?:selecting |choosing |the |a |available )?(?:saved camera|room presets?|rendering options?|visiting guests?|sales|revenue|paint|colors?|colours?|mortgage|ticket|prices?|preferences|settings|filters?|controls?|music|songs?|playlists?|materials?|textures?|themes?|camera controls?)\b',after):continue
  # In "list ... in the inventory", list is a verb. The inventory check above decides.
  if m[0]=='list' and re.search(r'\b(?:in|on|within|inside) (?:an? |the )?(?:[\w-]+ ){0,2}inventory\b',after):continue
  if m[0]=='table' and not re.search(r'\b(?:positions?|names?|coordinates?|dimensions?|inventory|objects?|equipment|parts?|items?|rows?|measurements?|columns?|locations?|data|values?|list|display|show)\b',before+after):continue
  return True
 return False




# Local prose edits need a direct writing target, not a property of that target.
LOCAL_PROSE=r'(?:chapters?|manuscripts?|(?:short )?stor(?:y|ies)|documents?|(?:field |project )?reports?|(?:reference |user )?guides?|lessons?|tutorials?|press releases?|scripts?|transcripts?|(?:episode )?summar(?:y|ies)|essays?|listing copy|catalog(?:ue)? entr(?:y|ies)|agendas?|proposals?)'
def editorial_action(text):
 # Disambiguate the task ("build a workspace") and its user's action ("can edit a transcript").
 if not (has(r'local ?storage|indexeddb|browser storage',text) and has(r'standalone|single.file',text) and has('html',text)):return text
 if not (has(r'chat|messaging|messages',text) and has(r'(?:build|create|make|implement|design) [^.!?]{0,72}(?:app|tool|workspace|desk|editor|site)',text)):return text
 if has(r'chat transcripts?|read.only|no editing|python|shell script|javascript|automation script',text):return text
 actor=r'(?!(?:not|never|no|cannot|only|without|avoid|disable|prevent|automatically)\b)[\w-]+'
 clause=rf'(?:(?:{actor} )can |let (?:the |a |an )?(?:{actor} ){{1,2}})'
 verb=r'(?:edit|write|draft|update|revise|rewrite|polish)'
 obj=r'(?:(?:an?|the|our|each|their|my|its|your) )?(?:(?:full|current|selected|new|first) )?'
 def normalize(m):
  if re.search(r"\b(?:never|no|without|avoid|cannot|do not|don.t|not|disable|prevent)(?: \w+){0,3} $",text[:m.start()]):return m[0]
  return m[1]+'revise the document'
 return re.sub(r'\b('+clause+')'+verb+' '+obj+r'(?:transcripts?|tutorials?|scripts?)(?=[.,;!?]|$| (?:and|while) (?:chat|message)\b)',normalize,text)


def local_prose_target(text):
 if not (has(r'local ?storage|indexeddb|browser storage',text) and has(r'standalone|single.file',text) and has('html',text)):return False
 if not has(r'writer|author|editor|writing|editorial|publishing|magazine|manuscript|book|story|novel|document|prose|media|journal|press|lesson|planning|course|content|copywriter|workspace|chat|messaging',text):return False
 if has(r'python|javascript|shell script|screen reader|database|log file|automation script|report builder|read.only|no editing',text):return False
 for match in re.finditer(r'\b(?:edit(?:ing|able|s)?|revis(?:e|ing|es)|draft(?:ing|s)?|writ(?:e|ing|es)|update|rewrite|compose) (?:(?:the|each|an?|their|our|its|your|this|my) )?(?:(?:current|entire|new|selected|full|first) )?'+LOCAL_PROSE+r'(?=$|[,.!?;]| (?:and|or|while|alongside|using|before|after|in|with|for)\b)',text):
  if re.search(r'\b(?:how to|never|do not|not|cannot|without|avoid|prevent|disable|no|can.t|don.t|unable to|instead of|rather than|automatically|disallow|only allowed to view)(?: [\w-]+){0,3} $',text[:match.start()]):continue
  return True
 return False

def prose_list(text):
 # Match writing itself, not metadata. Require an explicit editing verb and a complete object.
 if has(r'local ?storage|indexeddb|browser storage',text) and has(r'standalone|single.file',text) and has('html',text):
  body=r'(?:[\w-]+ (?:body|wording)|(?:wall|object|museum|exhibit) label text|abstracts?|(?:running |live )?commentary)'
  for m in re.finditer(r'\b(?:(?:edit|write|update|rewrite|draft|revise|compose|maintain|change) (?:(?:their|the|our|each|an?|its) )?'+body+r'|make (?:(?:the|our|each|its) )?'+body+r' editable)(?=$|[.,;!?]| (?:and|while|with|alongside)\b)',text):
   if not re.search(r'\b(?:read.only|never|cannot|without|not|no|automatically|do not|prevent|how to|disable|avoid|instead of|don.t|can.t)(?: \w+){0,3} $',text[:m.start()]) and not has(r'request body|response body|email body|message body|human body|html body|page body|form body|document body style|button wording|error wording|label wording',m[0]):
    return True
 if local_prose_target(text):return True
 # Match the text itself, not a date, title, link, schedule or other attribute.
 if re.search(r'\b(?:edit(?:able|ing)?|revis(?:e|ing)|draft(?:ing)?|writ(?:e|ing)|update|rewrite) (?:(?:a|an|the|each|our|their|its) )?(?:(?:[a-z-]+) ){0,2}(?:briefings?|handovers?|bulletins?|announcements?)(?=$|[.,;!?]| (?:and|or|with|in|for|while|alongside|using|on|from|through)\b)',text) and not has(r'(?:without|never|do not|cannot|not allowed to|disable|no) (?:edit(?:able|ing)?|revis(?:e|ing)|draft(?:ing)?|writ(?:e|ing)|update|rewrite)|(?:edit|update|revise) (?:the )?(?:links?|tags?|images?|icons?|titles?|dates?|covers?|messages?)',text):
  return True
 # Keep a separate messaging action out of the writing clause.
 text=re.sub(r'\band (?:exchange|exchanging) (?:(?:private|direct|team|short) )?messages with\b','and chat with',text)
 # A blurb is prose. Require it as the direct object, excluding artwork, links and settings.
 copy=r'(?:(?:back[- ]cover|(?:dust[- ])?jacket|cover) (?:copy|text|blurbs?)|(?:book )?blurbs?)'
 owner=r"(?:(?:the|an?|our|their|its|each|your) )?(?:(?:book|title|novel|edition|volume|publication|work)[’']s )?"
 for m in re.finditer(r'\b(?:edit(?:ing|able)?|revis(?:e|ing)|writ(?:e|ing)|draft(?:ing)?|update|rewrite) '+owner+copy+r'(?=$|[.,;!?]| (?:and|or|with|for|while|in|alongside|on|using)\b)',text):
  if not re.search(r'\b(?:how to|never|do not|cannot|without|prevent|avoid|disable|not allowed to|no|can.t)(?: \w+){0,2} $',text[:m.start()]):return True
 # Limit the match to the objects of an edit action, within one clause.
 fields=r'stage directions|(?:presenter|voiceover|voice-over|broadcast|radio|podcast|narration|screen|shooting|dialogue) scripts?|screenplays?|subtitles?|instructions?|synopsis|review text|(?:field|fitting|production|release|case) notes|descriptions?|(?:wall|exhibit|museum) labels?|(?:editorial|campaign|program|marketing|product|ad) copy|findings|observations?|meeting minutes|liner notes|(?:object|exhibit|artifact) captions?|runbooks?|playbooks?|entry text|procedure|introduction|acceptance criteria|(?:article |lesson |document |story )?body'
 if has(r'notebook|journal|lab|project|class|workspace|board',text):fields+=r'|notes?'
 if has(r'recipes?|cookbooks?|kitchen|dish(?:es)?|cooking',text):
  fields+=r'|method|directions|(?:cooking |preparation )?steps'
 if has(r'(?:lesson|article|story|document) (?:title and )?body editing',text):return True
 for m in re.finditer(r'\b(?:edit(?:able|ing|s)?|revis(?:e|es|ing)|writ(?:e|es|ing)|draft(?:s|ing)?|update|rewrite) ',text):
  clause=re.split(r'[.;!?]|\b(?:read|view|show|display|scale|send|chat|and message|see|browse|preview|but|without|except|not|about|with|for|include|and then)\b',text[m.end():m.end()+110],1)[0]
  if has(r'(?:request|response|message|email|form|html|page|human) body',clause):continue
  if has(r'messages?|profile|bio|of (?:the |a )?(?:group|channel|room)|payment|shipping|delivery|login|contact|chat|search|filter',clause):continue
  # Match an editable translation, not surrounding settings or a translated interface.
  if not re.search(r'\b(?:how to|learn to|automatically|never|do not|cannot|without|prevent|avoid|disable|not allowed to|no option to|can.t)(?: \w+){0,2} $',text[:m.start()]):
   obj=r'(?:(?:the|an?|our|their|each|your|its) )?(?:(?!(?:of|to|on|by|in|for|about|with|from|link|comment|review|message|price|title|cost|request|order|status)\b)[\w-]+ ){0,2}'
   # Match the article itself. Editing a headline, a link or a schedule is a separate task.
   article=r"(?:(?:the|an?|our|their|each|your|its|my|this|every) )?(?:(?:news|magazine|feature|journal|long-form|new|draft|full|current|selected|entire|travel|research) ){0,2}articles?"
   if has(r'local ?storage|indexeddb',text) and has(r'standalone|single.file',text) and has(r'html',text) and re.match(article+r"(?=$|[,.;!?]|\s+(?:and|or|with|for|in|on|from|alongside|using|before|after|via|while|during|within|through|by|per|at)\b)",text[m.end():]) and not re.search(r"\b(?:don.t|not|doesn.t|mustn.t|read.only|forbid|prevent|disallow|no need to|no ability to|no way to|instead of|rather than)(?: \w+){0,2} $",text[:m.start()]):
    return True
   # A brief is editable prose when it is the object, not a setting or an attachment.
   brief=re.match(obj+r'briefs?(?=$|[,.;!?]|\s+(?:and|or|with|for|in|on|from|alongside|using|before|after|via|while|during|within|through|by|per|at)\b)',text[m.end():])
   if brief and not has(r'cost|deadline|color|colour|format|title|link|template|filename|order|sort|status|attachment|metadata|permission|price|comment|review|access|about|how|only|automatically|never|not|of|to|on|in|by',brief[0]):return True
   target=r'(?:translations?(?: drafts?)?|translated (?:text|passages?|paragraphs?)|target(?:-language)? text)'
   if re.match(obj+target+r'(?:$|,| (?:and|or)\b| of (?:the |each |an? )?(?:passages?|chapters?|books?|stories|poems?|articles?)\b)',clause.strip()):return True
  if re.match(r'(?:a |an |the )?(?:short |brief )?(?:intro|introduction) to (?:my |our |the |a )?(?:team|group|channel|colleagues|members|crew|staff)\b',clause.strip()):continue
  # Require an edited essay itself. A title, link, assignment or review of it is a different object.
  if re.match(r'(?:(?:a|an|the|our|their|its|each) )?(?:[\w-]+ ){0,3}essays?(?:$|,| (?:and|or)\b)',clause.strip()) and not has(r'of|about|on|to|in|from|links?|comments?|messages?|filters?|order|price|filename',clause.split('essay',1)[0]):return True
  if re.search(rf'\b(?:{fields})\b(?! (?:titles?|names?|file ?names?|labels?|tags?|colou?rs?|fonts?|length|count|layout|style|metadata|(?:publication |release |print |delivery )?(?:dates?|schedule|deadline)|status|url|links?|permissions?)\b)',clause):return True
 return False



def editor_roles(text):
 # A human contact or a link target is not an editable text surface.
 role=r'(?:[\w-]+ ){0,2}editor'
 contact=r'(?:(?:chat(?:ting)?|speak|talk|connect|collaborate|coordinate) with|(?:chat|messaging|messages?) (?:for|to)|find|hiring|hire|contact|message|meet|ask|invite|assign|recruit|links? to|send (?:a |the )?message to) '
 article=r'(?:(?:a|an|the|our|my|your|their|any|another) )?'
 # Keep separate writing actions elsewhere in the request.
 text=re.sub(r'\b'+contact+article+role+r'\b(?! (?:pane|panel|sidebar|tab|component|widget|window|interface)\b)','contact',text)
 text=re.sub(r'\b(?:without|no|omit|disable|disabled|exclude|avoid|do not (?:add|build|include)) '+article+role+r'\b(?! (?:history|autosave|toolbar|shortcuts?|settings?)\b)',' ',text)
 text=re.sub(r'\b'+role+r' (?:is )?(?:disabled|unavailable|excluded|off)\b',' ',text)
 text=re.sub(r'\b'+role+r' (?=profiles?|bios?|listings?|jobs?|directories|vacancies|resumes?|portfolios?)\b','contact ',text)
 return text


def writing_with_chat(msg,ids):
 # History isolation matters even when there is no version browser.
 topics=set(ids)
 if 'feed' in topics and re.search(r'\bchat room\b',msg,re.I):
  # Recheck only the ambiguous phrase. Preserve independently requested feeds.
  clean=re.sub(r'\bchat room\b','chat',msg,flags=re.I)
  if not has(r'feed|timeline|posts?|news|stream|activity log',clean.lower()) and 'feed' not in plan(clean)[0]:topics.discard('feed')
 if {'outcome','outbox'}<=topics and has(r'outbox',msg.lower()) and not has(r'email|newsletter|undo send|scheduled send|publish(?:ing)?|file transfers?|uploads?|imports?|exports?',msg.lower()):
  topics.remove('outcome')
 if 'feed' in topics and has(r'shared scratchpad|compose memos?',msg.lower()) and not has(r'feed|timeline|posts?',msg.lower()):topics.discard('feed')
 if 'gallery' in topics and has(r'gallery manager',msg.lower()) and has(r'(?:object|exhibit|artifact) captions?',msg.lower()) and not has(r'thumbnails?|lightbox|images?|photos?|slideshow|albums?',msg.lower()):topics.discard('gallery')
 if 'sortable' in topics and prose_list(' '.join(msg.lower().split())):topics.discard('sortable')
 if not topics&{'outbox','chat'} or topics-{'editor','edits','versions','outbox','chat','reentry','preview'}:return False
 text=' '.join(msg.lower().split())
 text=editorial_action(text)
 # Tutorial content inside an editor is distinct from a tutorial about chat.
 if local_prose_target(text):
  text=re.sub(r'\b((?:editors?|authors?|writers?|users?|people) can (?:edit|write|draft|update|revise) (?:the |a )?)tutorial(?= (?:and|while) (?:chat|message)\b)',r'\1document',text)
 # Artwork requested inside an interactive product should not silence editor checks.
 # Distinguish a requested illustration from artwork inside a working app.
 # Artwork enumerated as a per-item asset can coexist with working text editors.
 unit=r'(?:each|every) (?:[\w-]+ ){1,2}'
 item_art=rf'(?:give {unit}|{unit}(?:gets|has) |(?:add|include) )'+r'(?:an?|the|its own) (?!(?:[\w-]+ ){0,2}(?:ui|editor|app|screen|dialog|interface|dashboard|chat|workspace|site|page|form|window|mockup)\b)(?:[\w-]+ ){0,3}illustration'
 text=re.sub(r'\b'+item_art+r'(?=[.,;!]|$| and\b| with (?:an? )?(?:caption|title|price|label|legend)\b| to (?:each|every) [\w-]+\b)','include artwork',text)

 if has(r'(?:create|build|generate|make|design|draw|render) (?:an? |the )?(?:[\w-]+ ){0,3}illustration of',text):return False
 text=re.sub(r'\b(?:include|add|show|display|has|have|give (?:each|every) (?:[\w-]+ ){0,1}[\w-]+) (?:an? |the )?(?:[\w-]+ ){0,3}illustration of (?:each|its|the|a|an) (?!(?:[\w-]+ ){0,3}(?:editor|app|screen|dialog|interface|dashboard|chat|workspace|site|page|form|window)\b)(?:[\w-]+ ){0,2}[\w-]+(?=[.,;!]|$| (?:on|in|for|with|per|beside|alongside)\b)','include artwork',text)
 text=re.sub(r'\b(?:include|add|show|display) (?:an? |the )?(?:[\w-]+ ){0,3}illustration(?= (?:for each|beside|next to|alongside|per) |[.,;!]|$)','include artwork',text)
 if has(r'(?:marketing|landing|promotional) (?:page|site)|(?:chat|messaging) (?:is )?(?:disabled|excluded|unavailable)|(?:post(?:ing)? |send(?:ing)? )?links? to (?:the |a |an )?(?:document |text |report )?editor|(?:write|send) notes to (?:one another|each other)|dashboard (?:about|showing)|screenshots?|illustration|walkthrough|tutorial(?! with an? editable)|read.only|view.only|cannot edit|profile descriptions?|chat transcripts?|message editor',text):return False
 text=re.sub(r'\b(?:no|without|omit) (?:a |the )?(?:message|chat) (?:queue|history|notifications?|search)\b',' ',text)
 if has(r'(?:no|omit|exclude|without|disable|do not (?:add|include|provide|allow)|never include) (?:an? |the |any )?(?:team |live |project |group |document |text )?(?:chat|messages?|messaging|editing|editor)',text):return False
 if has(r'(?:chat|messaging) (?:is )?(?:turned off|off|switched off)',text):return False
 if has(r'(?:chat rooms?|team chat|chat) (?:is |are )?(?:disabled|off|excluded|unavailable)|(?:no|without|exclude|disable|omit) (?:an? |the |any )?(?:live |group |team |private )?chat rooms?',text):return False
 if has(r'(?:activity|posts?|news) feed',text):return False
 text=editor_roles(text)
 if prose_list(text):return True
 if has(r'editor for (?:the |my |our )?(?:captions?|subtitles?|books?|poetry|poems?|lyrics?|screenplays?|translations?|chapters?|documents?|manuscripts?)\b(?=$|[,.!;]| (?:and|with|in|for|while|alongside|using|on|from|through)\b)',text):return True
 if has(r'(?:captions?|subtitles?|books?|poetry|poems?|lyrics?|screenwriting|screenplays?|translation) editor',text):return True
 if has(r'(?:edit|revise|draft|write|compose|rewrite) (?:(?:the|a|an|their|my|each) )?(?:captions?|subtitles?|poems?|lyrics?|screenplays?)(?=$|[,.!;]| (?:and|with|in|for|while|alongside|using|on|from|through)\b)',text):return True
 text=re.sub(r'\b(?:article|recipe|document|notes?|report|chapter|story) (?=links?|title|yield|name|tags?|author|metadata|headline|image|photo|icon)','',text)
 noun=r'(?:agendas?|documents?|notes?|scripts?|articles?|summaries|summary|recipes?|reports?|manuscripts?|chapters?|paragraphs?|essays?|rundowns?|memos?|transcripts?)'
 action=r'(?:writ(?:e|ing)|revis(?:e|ing)|draft(?:ing)?|edit(?:able|ing)?|take|taking|compose|composing|author(?:ing)?)'
 return has(rf'text editor|{noun} editor|{action} (?:(?!(?:and|messages?|in|to|or|send|about|with|for)\b)[\w-]+ ){{0,3}}{noun}|{noun} (?:that )?(?:you|we|users|people|authors|editors) can (?:write|edit|revise)',text)

def manual_sequence(text):
 # Keep purchase tracking, sorting preferences, and playback settings separate.
 items=r'(?:tracks?|segments?|(?:short )?films?|screenings?|slides?|scenes?|chapters?|stops?|episodes?|sections?|panels?|agenda items?|lessons?|modules?|clips?|activities|questions?)'
 article=r'(?:(?:a|the|their|our|its) )?'
 rules=(
  rf'(?:change|adjust|edit|set|revise|customize|rework) {article}(?:{items}|running) (?:order|sequence)',
  rf'(?:change|adjust|edit|set|revise|customize|rework) {article}(?:order|sequence) of {article}{items}',
  rf'move {article}{items} (?:up or down|up and down|earlier or later|earlier and later)',
 )
 for m in re.finditer(r'\b(?:'+'|'.join(rules)+r')\b',text):
  if re.search(r'\b(?:cannot|never|do not|don.t|must not|without|no option to|disable|disallow|unable to|automatically|auto|can.t|how to|prevent|not allowed to)(?: \w+){0,3} $',text[:m.start()]):continue
  if re.match(r' (?:by|based on|status|tracking|number|history|settings?|confirmation|details?|receipts?|requests?|forms?|purchases?|titles?|automatically|via a sort|sort|algorithm)\b',text[m.end():]):continue
  return True
 return False


def local_editors(cue):
 # Reserve recovery semantics before adding field-specific checks.
 text=("UX Instinct - Design first. Follow the brief and design skill. Preserve design. Draft new UI and main flow before UX checks. "
       "Keep native typing, selection and IME. Scope undo and redo to the focused field and project, even with empty history. "
       "For prose and chat, isolate native history for these two only. Both get one titled srcdoc iframe each per project. Keep mounted on switch. "
       "Undo and redo both via browser Undo and shortcuts separately. Save prose unchanged and edited. Keep chat draft and Redo. "
       "Check scripts parse, editors open, 320px. Keep Tab order. Use source-checked postMessage, never use contentDocument. Check self.origin. "
       "Bind direct Send click. Clear on enqueue. Keep any iframe, replace matching input and rebind handlers. Ignore blur saves from retired inputs. "
       "Queue before await. Focus before await. Type without clicking. Never steal focus or revive a sent message. Keep failed and newer drafts. "
       "Save only changed fields, even on close. Exclude preedit. Use addEventListener for compositionend. Verify IME commit on reload. "
       "IME cancel adopts newer tab drafts. Only on conflict, both drafts selectable on reopen. "
       "Queue once per project and draft revision. Keep intentional repeats. Verify two reconnects. Offline, click Send at its center. ")
 if 'native number inputs' in cue:
  text=text.replace('Clear on enqueue. Keep any iframe','Clear on enqueue and keep any iframe')
  text+='Use native number inputs. Test Up/Down. '
 if 'keyboard moves' in cue:text+='Alt+Up/Down keyboard moves on handles. Keep IDs, drafts and focus. '
 if 'Retry per item' in cue:text+='Show queued/sent/failed and Retry per item. '
 text+='Test controls at short heights. Keep hierarchy and alternatives.'
 resolved=text.replace('Save prose unchanged and edited. ', '').replace('both drafts selectable on reopen.', 'both drafts selectable on reopen. Save keeps both. Persist chosen ID even unchanged. Fresh tab opens choice.')
 if len(resolved)>LIMIT:
  resolved=resolved.replace('Preserve design. Draft new UI and main flow before UX checks.', 'Design UI and flow before UX checks.').replace('Undo and redo both via browser Undo and shortcuts separately.', 'Test browser Undo and shortcut undo/redo.')
 return resolved if len(resolved)<=LIMIT else text



def field_guidance(msg,ids,stage):
 msg=editorial_action(msg.lower())
 text=' '.join(msg.lower().split())
 cue='Use distinct text controls. Scope undo and redo to the focused field and project, even with empty history. '
 cue+='Keep native typing, selection and IME composition. Edit notes, type a message, then undo notes first. Verify chat and focus stay put. Test browser Undo and Ctrl/Cmd+Z with Shift redo. '
 cue+='Where projects exist, switch mid-draft and return. Never mix fields or revive a sent message with undo. Keep unsent edits on failure. Only clear the sent revision after success. '
 if prose_list(text) and not has(r'textareas?',text):
  cue=cue.replace('Edit notes, type a message, then undo notes first. Verify chat and focus stay put. ','').replace('Test browser Undo and Ctrl/Cmd+Z with Shift redo. ','')
  standalone=has(r'standalone|single.file',text) and has('html',text)
  plain=not has(r'i?frames?|srcdoc|embedded (?:documents?|pages?|content)|contenteditable|prosemirror|tiptap|codemirror|monaco|shadow dom|rich.text',text)
  cue+='For prose and chat, isolate native history for these two only. Type in both. Undo prose then chat. Redo both. Check focus and values via browser Undo and shortcuts separately. '
  if standalone:
   cue=cue.replace('Use distinct text controls. ','').replace('Where projects exist, switch mid-draft and return. ','Switch projects mid-draft and return. ')
   cue+='Check scripts parse, editors open and 320px fit. Use addEventListener for compositionend. Verify IME commit on reload. '
   if plain:
    cue+='If both are open, use one titled srcdoc iframe each. Keep Tab order. Use source-checked postMessage, never use contentDocument. '
  if has(r'yield|quantity|quantities|servings?|portions?',text):
   cue+='Use native number inputs. Test Up/Down with drafts. '

 if has(r'standalone|single.file',text) and has('html',text) and has('textareas?',text) and not has(r'i?frames?|srcdoc|contenteditable|prosemirror|tiptap|codemirror|monaco|shadow dom|(?:no|avoid|without) (?:any )?embedded (?:documents?|pages?|content)',text):
  cue+='Native browser history can cross fields. For these standalone textareas use one titled srcdoc iframe per field per project. Keep the same design, labels and Tab order. Use source-checked postMessage in opaque sandboxes, never contentDocument. Verify browser Undo twice across fields, then Redo both in order, separately from shortcut tests. '

 if has(r'local ?storage|indexeddb|autosave|persist\w*',text) and not has(r'(?:no|without|disable|avoid|do not use) (?:any )?(?:autosave|persistence|storage|local ?storage|indexeddb)',text):
  cue+='Save only changed fields by project, including on close. Exclude IME preedit. Recover confirmed text on reopen without overwriting a newer draft in another tab. '
 if 'outbox' in ids and not has(r'(?:no|without|disable|avoid) (?:an? )?(?:(?:message|chat) )?(?:offline|queue|outbox)',text):
  cue+='Queue once per project and draft revision. Keep intentional repeats. Reconnect twice and check the transcript. '
  if prose_list(text) and not has(r'textareas?',text):
   cue+='With offline banners visible, click Send at its center. Keep footers clear of controls and totals at short heights. '
 if prose_list(text) and not has(r'textareas?',text) and standalone and plain:
  cue=cue.replace('Scope undo and redo to the focused field and project, even with empty history. Keep native typing, selection and IME composition. Switch projects mid-draft and return. Never mix fields or revive a sent message with undo. Keep unsent edits on failure. Only clear the sent revision after success. ', 'Keep native typing, selection and IME. Scope undo and redo to the focused field and project, even with empty history. Switch mid-draft and return. On successful Send keep any iframe, replace matching input and rebind handlers. Type again without clicking. Never steal focus or revive a sent message. Keep failed and newer drafts. ')
  cue=cue.replace('Type in both. Undo prose then chat. Redo both. Check focus and values via browser Undo and shortcuts separately.', 'Undo prose then chat, redo both via browser Undo and shortcuts separately.')
  cue=cue.replace('If both are open, use one titled srcdoc iframe each. Keep Tab order. Use source-checked postMessage, never use contentDocument.', 'If both are open, use one titled srcdoc iframe each. Keep Tab order. Use only source-checked postMessage across frames, never use contentDocument. Check self.origin. Use direct Send click handlers.')
  cue=cue.replace('Save only changed fields by project, including on close. Exclude IME preedit. Recover confirmed text on reopen without overwriting a newer draft in another tab.', 'Save changed fields per project on close too. Exclude preedit. Restore confirmed edits. Preserve newer drafts across tabs.')
  cue=cue.replace('With offline banners visible, click Send at its center. Keep footers clear of controls and totals at short heights.', 'Offline, click Send at its center. Keep controls and totals clear at short heights.')
 if 'outcome' in ids and 'outbox' in ids:
  cue=cue.replace('Keep controls and totals clear at short heights.', 'Keep controls clear at short heights.')
  if 'native number inputs' in cue:cue=cue.replace('Switch mid-draft and return. ','')
  cue+='Show queued/sent/failed and Retry per item. '
 if 'sortable' in ids or (prose_list(text) and manual_sequence(text)):
  cue=cue.replace('Keep controls clear at short heights.', 'Keep controls clear.').replace('Reconnect twice and check the transcript.', 'Check delivery after two reconnects.')
  cue=cue.replace('Switch mid-draft and return. ','').replace('Keep controls and totals clear at short heights.','Keep controls clear.')
  cue+='Use Alt+Up/Down for keyboard moves on handles. Keep IDs, drafts and focus. '
 if 'Preserve newer drafts across tabs.' in cue and 'outbox' in ids and 'Queue once per project' in cue and not has(r'no (?:drafts?|storage|persistence)|without (?:drafts?|storage|persistence)|do not (?:store|save|persist)|single.tab only|session.only|ephemeral|private mode|never (?:save|persist|store)|disable (?:storage|saving|persistence)',text):
  cue=cue.replace('Save changed fields per project on close too. Exclude preedit. Restore confirmed edits. Preserve newer drafts across tabs.','Save changed fields on close too. Exclude preedit. IME cancel adopts newer drafts across tabs. Only on conflict keep both drafts selectable on reopen.')
  for before,after in {'For prose and chat, isolate native history for these two only. Undo prose then chat, redo both via browser Undo and shortcuts separately.': 'For prose and chat, isolate native history for these two only. Undo each, redo both via browser Undo and shortcuts separately.', 'Use only source-checked postMessage across frames, never use contentDocument.': 'Use source-checked postMessage, never use contentDocument.'}.items():cue=cue.replace(before,after)
 # In a single editing document, even hidden inputs can consume another project's Undo.
 if 'one titled srcdoc iframe each' in cue:
  cue=cue.replace('If both are open, use one titled srcdoc iframe each. ', '')
  cue=cue.replace('For prose and chat, isolate native history for these two only.', 'For prose and chat, isolate native history for these two only. Both get one titled srcdoc iframe each per project. Keep mounted on switch.')
  cue=cue.replace('Check delivery after two reconnects.', 'Verify two reconnects.').replace('Keep controls and totals clear at short heights.', 'At short heights check controls and totals.').replace('Check scripts parse, editors open and 320px fit.', 'Check scripts parse, editors open, 320px.').replace('Type again without clicking.', 'Focus before await. Type without clicking.').replace('Check self.origin. Use direct Send click handlers.', 'Check self.origin. Bind direct Send click.').replace('On successful Send', 'On Send success').replace('Only on conflict keep both drafts selectable on reopen.', 'Only on conflict, both drafts selectable on reopen.').replace('Use Alt+Up/Down for keyboard moves on handles.', 'Alt+Up/Down keyboard moves on handles.')

 body=stage+'Then, before finishing, apply this when relevant. '+cue+'Keep the focal point, hierarchy and usable alternatives intact.'
 extra='Ignore blur saves from retired inputs. '
 anchor='Focus before await.'
 if anchor in cue and len(body)+len(extra)<=LIMIT:
  body=body.replace(anchor,extra+anchor,1)
 if anchor in cue and 'Queue once per project' in cue and 'indexeddb' in text and 'both drafts selectable' in cue and prose_list(text):
  # Keep local transaction timing explicit for asynchronous stores.
  alternate=local_editors(cue).replace('Clear on enqueue.', 'Clear on queue commit.')
  if len(alternate)<=LIMIT:return alternate
 if anchor in cue and 'Queue once per project' in cue and 'localstorage' in msg.lower():
  if 'Both get one titled srcdoc iframe each per project.' in cue and 'both drafts selectable' in cue:
   compact=local_editors(cue)
   if len(compact)<=LIMIT:return compact
  candidate=body.replace('Switch mid-draft and return.', 'Switch and return.').replace('On Send success keep','Clear on enqueue. Keep').replace(anchor,'Queue before await. '+anchor,1)
  if len(candidate)<=LIMIT:body=candidate
 return body



def chat_direction(msg,ids):
 if not set(ids)&{'chat','outbox'}:return False
 text=' '.join(msg.lower().split())
 lang=r'\b(?:arabic|hebrew|urdu|farsi|persian|pashto|rtl|right[ -]to[ -]left|mixed[ -]direction|bidirectional text)\b'
 if not re.search(lang,text):return False
 if re.search(r"\b(?:no|not|without|never|avoid|omit|exclude|disable|don.t|skip)\b[^.,;!?]{0,32}"+lang,text):return False
 if re.search(lang+r' (?:later|out of scope|not supported|is excluded|numerals?|digits?|numbers?|rugs?|carpets?|coffee|cats?|food|cuisine|restaurants?|calligraphy)\b|\b(?:ios|swiftui|android|kotlin|flutter|react native|native app|rtl simulation)\b',text):return False
 return True

def initial_camera(msg,cue):
 if 'Pick visible geometry.' not in cue:return cue
 # Respect explicit camera directions. A fixed view may need a separate grip.
 if re.search(r'\b(?:fixed|locked|specified|prescribed|unchanged|preserve|keep|match|retain|exact|custom|front|side|top|top.down|orthographic|isometric|overhead|edge.on|first.person|bird.s.eye)\b[^.!?\n]{0,40}\b(?:view|framing|camera|perspective|angle)\b|\b(?:camera|view)\b[^.!?\n]{0,32}\b(?:fixed|locked|unchanged|azimuth|elevation|degrees|edge.on)\b',msg,re.I):return cue
 s=cue.replace('Pick visible geometry.','Avoid edge-on starts for draggable parts. Pick visible geometry.')
 if len(s)<=LIMIT:return s
 for a,b in [
  ('Avoid scene/label overlap on desktop, split and phone.', 'No label overlap desktop/split/phone.'),
  ('Distinguish projection/storage names.', 'Distinct projection/storage IDs.'),
  ('Keep grab offset. Raycast pivot plane.', 'Raycast pivot plane, keep offset.'),
  ('Shift-drag if free: 4px/degree. Rebase on toggle.', 'Free Shift-drag 4px/degree. Rebase toggle.'),
  ('Keep typing history per edition.', 'Undo per edition.'),
  ('Clone both texts. Archive edits first.', 'Clone both. Archive edits.'),
  ('Clear on durable enqueue. Retry by ID online.', 'Clear on durable enqueue. Retry by ID.'),
  ('Keep reply IDs and scroll.', 'Keep reply IDs/scroll.'),
  ('Test immediate Ctrl+Shift+Z twice to replay restore then typing.', 'Test immediate Ctrl+Shift+Z twice: replay restore then typing.'),
  ('Sync tabs by project, field and part key.', 'Sync tabs by project/field/part key.'),
 ]:
  s=s.replace(a,b)
  if len(s)<=LIMIT:return s
 return cue


def script_scope(msg,cue):
 if 'Pick visible geometry.' not in cue or 'Check startup' not in cue:return cue
 if not re.search(r'\bhtml\b',msg,re.I) or not re.search(r'\b(?:standalone|self[ -]contained|single[ -]file|one file)\b',msg,re.I):return cue
 if re.search(r'\b(?:modules?|esm|react|vue|svelte|angularjs|iife|global (?:functions?|bindings?|scope|variables?)|inline (?:handlers?|onclick)|onclick)\b',msg,re.I):return cue
 new=cue.replace('Check startup','Use IIFE. Check startup',1)
 if len(new)<=LIMIT:return new
 for old,short in [
  ('Avoid edge-on starts for draggable parts.', 'Avoid edge-on starts.'),
  ('Reproject grip on resize.','Resize reprojects grip.'),
  ('Keep grab offset. Raycast turn plane.', 'Raycast turn plane, keep offset.')
 ]:
  new=new.replace(old,short)
  if len(new)<=LIMIT:return new
 return cue

def consumed(msg,cue):
 if not all(x in cue for x in ('Prefix SVG IDs.', 'Retire sent history across tabs.', 'Bind Send click', 'Use IIFE.')):return cue
 new=cue.replace('Prefix SVG IDs.', 'Prefix SVG IDs. Test tab content.').replace('Keep later edits.', 'Clear sent draft on same rev. Keep later edits.')
 for old,short in [
  ('Avoid edge-on starts for draggable parts.', 'Avoid edge-on starts.'),
  ('Sync tabs by project, field and part key.', 'Sync tabs per project/field/part.'),
  ('Reproject grip on resize.', 'Resize reprojects grip.'),
  ('Test immediate Ctrl+Shift+Z twice to replay restore then typing.', 'Try immediate Ctrl+Shift+Z x2: replay restore then typing.'),
  ('No label overlap desktop/split/phone.', 'No overlap desktop/split/phone.'),
  ('Ignore typing and IME.', 'Skip typing/IME.'),
  ('Test immediate Ctrl+Shift+Z twice: replay restore then typing.', 'Try immediate Ctrl+Shift+Z x2: replay restore then typing.'),
  ('Distinct projection/storage IDs.', 'Separate view/store IDs.'),
  ('Avoid direct frame reads.', 'No direct frame reads.'),
  ('Focus picked part.', 'Focus pick.'),
  ('Escape, Tab away, blur, cancel or lost capture restores pose and redo.', 'Escape/Tab/blur/cancel/lost capture restores pose and redo.'),
  ('Ignore late release.', 'Ignore late up.'),
  ('Send A, type B, undo to empty and again. Redo only B.', 'Send A, type B. Undo twice to empty. Redo only B.')
 ]:
  if len(new)<=LIMIT:return new
  new=new.replace(old,short)
 return new if len(new)<=LIMIT else cue



def guidance(msg,inline=False,script=None):
 cue=compose_guidance(msg,inline,script)
 if inline and cue:cue=initial_camera(msg,cue)
 if inline and cue:cue=script_scope(msg,cue)
 if inline and cue:cue=consumed(msg,cue)
 # More than one body of prose can be visible next to a composer.
 # A shared native history can undo a sibling textarea instead of the focused one.
 if inline and 'these two only' in cue:
  bodies=set(re.findall(r'\b(?:intro(?:duction)?|script|body|summary|abstract|transcript|synopsis|description|caption|outline|article|notes?|headline|draft|report|chapter|blurb|lead|copy|brief|instructions|rationale|proposal|translation|commentary|text|manuscript)s?\b',msg.lower()))
  if (len(bodies)>1 and (len(re.findall(r"\beditable\b",msg,re.I))>=2 or re.search(r"\b(?:edit|editable|write) (?:[\w-]+ ){0,3}(?:intro(?:duction)?|summary|headline|abstract|outline|synopsis) and (?:the |an? |full )?(?:script|body|article|description|text|report|manuscript)\b",msg,re.I))) or re.search(r'\b(?:two|three|multiple|several|both|[2-9]) (?:editable )?(?:fields|editors|textareas|text areas|sections|passages)\b',msg,re.I):
   cue=cue.replace('For prose and chat, isolate native history for these two only.', 'Separate Undo for EVERY prose field and chat.').replace('Both get one titled srcdoc iframe each per project.', 'One titled srcdoc iframe per field per project. Never group textareas.').replace('Undo prose then chat, redo both via browser Undo and shortcuts separately.', 'Type in all. Refocus first. Undo only it. Redo. Test native and shortcut.').replace('If both are open, use one titled srcdoc iframe each.', 'Use one titled srcdoc iframe per field.').replace('Type in both. Undo prose then chat. Redo both.', 'Type in all. Undo first only. Redo it.')
 # A send consumes the matching revision even when that tab still has focus.
 if inline and 'Separate Undo for EVERY prose field' in cue and 'Preserve newer drafts across tabs.' in cue:
  update=cue.replace('Preserve newer drafts across tabs.', 'Send once per shared draft revision ID. Recheck at commit. On remote Send retire matching text and Undo even if focused. Keep newer edits. Retyping identical text gets a new ID.')
  if len(update)<=LIMIT:cue=update
 if inline and 'both drafts selectable' in cue:
  follow=cue.replace('Type without clicking.', 'Type without clicking. Never autofill alternatives on Send.')
  compact=follow.replace('Keep native typing, selection and IME.', 'Native typing, selection and IME.')
  compact=compact.replace('Preserve design. Draft new UI and main flow before UX checks.', 'Draft UI and main flow before UX.')
  compact=compact.replace('Undo and redo both via browser Undo and shortcuts separately.', 'Test both via browser Undo and shortcuts separately.')
  compact=compact.replace('IME cancel adopts newer tab drafts.', 'IME cancel adopts newer tab drafts. Sync clean focused fields across tabs.')
  remote=compact.replace('Test both via browser Undo and shortcuts separately.', 'Test browser Undo and shortcuts separately.').replace('Test controls at short heights.', 'Test short heights.')
  remote=remote.replace('rebind handlers.', 'rebind handlers. Also on remote Send.')
  if len(remote)>LIMIT:
   remote=remote.replace("Keep hierarchy and alternatives.","Keep hierarchy and options.").replace('Label chart axes and units. Keep values readable without hover.', 'Label chart axes and units. No hover-only UI.')
  if 'Keep mounted on switch.' in remote and re.search(r'\b(?:stories|manuscripts?|articles?|chapters?|documents?|essays?)\b',msg,re.I):
   place=remote.replace('Keep mounted on switch.', 'Keep mounted on switch. Keep selection and scroll. Skip hidden resize.')
   if len(place)<=LIMIT:return place
  if len(remote)<=LIMIT:return remote

  if len(compact)<=LIMIT:return compact
  if len(follow)<=LIMIT:return follow
 if (inline and cue and 'Separate orbit.' in cue and 'Pick visible geometry.' in cue
     and re.search(r'\borbit(?:s|ing)?\b',msg,re.I)
     and not re.search(r'\b(?:zoom\w*|wheel\w*|scroll\w*|fixed|locked|orthographic|embedded|iframe|kiosk|touch[- ]only|keyboard[- ]only|orbit[- ]only|only orbit|no camera|no orbit)\b',msg,re.I)):
  extra=cue.replace('Separate orbit.', 'Separate orbit. Bound wheel zoom on viewer focus.',1)
  for old,short in [
   ('Distinct projection/storage IDs.', 'Separate view/store IDs.'),
   ('Avoid direct frame reads.', 'No direct frame reads.'),
   ('Escape, Tab away, blur, cancel or lost capture restores pose and redo.', 'Escape/Tab/blur/cancel/lost capture restores pose and redo.'),
   ('Ignore late release.', 'Ignore late up.'),
   ('Send A, type B, undo to empty and again. Redo only B.', 'Send A, type B. Undo twice to empty. Redo only B.'),
   ('Focus picked part.', 'Focus pick.'),
   ('Separate orbit. Bound wheel zoom on viewer focus.', 'Separate orbit. Focused wheel zoom.')
  ]:
   if len(extra)<=LIMIT:break
   extra=extra.replace(old,short)
  if len(extra)<=LIMIT:cue=extra


 if inline and cue and 'Pick visible geometry.' in cue:
  revised=cue.replace('Resize reprojects grip.', 'Rebase on scroll/resize.').replace('Reproject grip on resize.', 'Rebase on scroll/resize.')
  if len(revised)>LIMIT:revised=revised.replace('Rebase on scroll/resize.','Rebase scroll/resize.')
  if len(revised)<=LIMIT:cue=revised


 if inline and cue and 'Pick visible geometry.' in cue and 'wheel zoom' in cue:
  revised=cue.replace('Bound wheel zoom on viewer focus.', 'Bound unmodified wheel zoom on focus.').replace('Focused wheel zoom.', 'Focused unmodified wheel zoom.')
  revised=revised.replace('Resize: reproject the grip with offset.', 'Scroll/resize: reproject grip & offset.')
  for old,short in [
   ('Use distinct names for storage and projection.', 'Distinct storage and projection names.'),
   ('Rebase on scroll/resize.', 'Rebase scroll/resize.'),
   ('Clamp pose, keep raw total.', 'Clamp pose, keep raw sum.'),
   ('Preserve remote edits or stop.', 'Keep remote edits or stop.'),
   ('Unwrap signed angles.', 'Unwrap angles.')
  ]:
   if len(revised)<=LIMIT:break
   revised=revised.replace(old,short)
  if len(revised)<=LIMIT:cue=revised

 if inline and cue and 'Retire sent history across tabs.' in cue and 'Native Undo per field/project.' in cue and not re.search(r'\b(?:keep|preserve|reuse|retain|never replace|do not replace)\b.{0,42}\b(?:node|element|textarea|input|composer|dom)\b',msg,re.I):
  revised=cue.replace('Retire sent history across tabs.', 'Retire sent history across tabs. Replace/rebind cleared composer.')
  for old,short in [
   ('Undo local typing first, then BOTH texts from either field.', 'Undo local typing, then BOTH texts via either.'),
   ('Send A, type B. Undo twice to empty. Redo only B.', 'Send A, type B. Undo x2 empty. Redo only B.'),
   ('Group repeats to keyup.', 'Group to keyup.'),
   ('Rebase on scroll/resize.', 'Rebase scroll/resize.'),
   ('Clamp pose, keep raw total.', 'Clamp pose, keep raw sum.'),
   ('Ignore late up.', 'Skip late up.'),
   ('Native Undo per field/project.', 'Native Undo/field/project.'),
  ]:
   if len(revised)<=LIMIT:break
   revised=revised.replace(old,short)
  if len(revised)<=LIMIT:cue=revised

 if inline and cue and not re.search(r'\b(?:send (?:the )?(?:latest|newest|current) (?:draft|version|text) on (?:release|click)|send on (?:pointerdown|press)|no send button|keyboard[- ]only)\b',msg,re.I):
  if 'Send once per revision.' in cue and 'Retire sent history across tabs.' in cue:
   revised=cue.replace('Send once per revision.', 'Send once per rev unchanged since press.')
   for old,short in [
    ('Ctrl/Cmd+Z, Shift redo in scene or slider.', 'Scene/slider Ctrl/Cmd+Z, Shift redo.'),
    ('Native Undo per field/project.', 'Native Undo/field/project.'),
    ('Ignore late up.', 'Skip late up.'),
    ('Separate view/store IDs.', 'Unique view/store IDs.'),
    ('Styled titled srcdoc.', 'Style titled srcdoc.'),
    ('Sync tabs per project/field/part.', 'Sync tabs by project/field/part.'),
    ('Save edits only. Skip preedit.', 'Save edits only, no preedit.')
   ]:
    if len(revised)<=LIMIT:break
    if len(short)<len(old):revised=revised.replace(old,short)
   if len(revised)<=LIMIT:cue=revised
  elif ('Keep drafts per room' in cue or 'Only clear the sent revision' in cue) and re.search(r'\b(?:shared drafts?|sync(?:ed|s|ing)? drafts?|cross[- ]tab|multiple tabs|another tab|two tabs)\b',msg,re.I):
   private=re.search(r"\b(?:no|without|disable|avoid|never|do not|don.t|must not|cannot|mustn.t|not)\s+(?:(?:allow|enable|use|support|any|ever|automatically)\s+){0,2}(?:(?:shared|synced|synchronized|cross[- ]tab)\s+drafts?|(?:share|sync|synchronize|sharing|syncing)\s+(?:the |my |their |our |message )?drafts?|draft\s+(?:sharing|sync(?:ing)?|synchronization))\b|\b(?:unshared|unsynced|per[- ]tab|tab[- ]local|isolated|separate)\s+(?:message )?drafts?\b|\bdrafts?\s+(?:(?:that|must|should|are|stay|remain|keep|be|is|always|only)\s+){0,4}(?:separate|isolated|independent per tab|per[- ]tab|tab[- ]local|not (?:shared|synced)|local to (?:each|one|the current) tab)\b",msg,re.I)
   # Privacy can describe audience even when a draft syncs between the author's tabs.
   limited=re.search(r'\b(?:private (?:message )?drafts?|drafts? (?:are |stay |remain )?private)\b',msg,re.I)
   sharing=re.search(r'\b(?:sync(?:ed|ing)?|share(?:d)?) (?:my |private |message )*drafts?\b|\bdrafts? [^.;!?]{0,32}\b(?:sync(?:ed|s)?|shared) (?:across|between)\b',msg,re.I)
   if not private and (not limited or sharing):
    extra=' Cancel Send if the room or draft revision changed between press and click. Keep the newer draft.'
    full=extra+' Require a matching pointer press for pointer clicks, even if the same words return. Never fall back to the latest draft. Allow keyboard activation separately.'
    if not re.search(r'\b(?:cancel|abort|discard|invalidate|drop|reset|stop)\b[^.!?]{0,60}\b(?:blur|hidden|focus loss|losing focus|switch(?:es|ing)? tabs?|tab switch|leave|leaving|hiding)\b|\b(?:blur|focus loss|tab switch)\b[^.!?]{0,32}\b(?:cancels?|aborts?|invalidates?|stops?)\b',msg,re.I):
     stable=full+' Tab switch alone keeps the press. Send once only on a matching click. Cancel on pointercancel or outside release.'
     if len(cue+stable)+189<=LIMIT:full=stable
    if len(cue+full)<=LIMIT:cue+=full
    elif len(cue+extra)<=LIMIT:cue+=extra
    if 'Keep drafts per room' in cue and not re.search(r"\b(?:read[- ]only|view[- ]only|no sending|without sending|no (?:message )?composer|no undo|disable undo|without undo|(?:keep|preserve|retain) (?:the )?(?:sent |native |existing )?(?:undo|history)|undo send|recall sent|no remount|never remount)\b",msg,re.I):
     history=' When clearing a confirmed send in either tab, replace and rebind the textarea to reset native history. Preserve focus and newer edits. Send A, type B, undo twice then redo. Never revive A.'
     if len(cue+history)<=LIMIT:cue+=history 
 if inline and cue and 'Keep drafts per room' in cue:
  visual=' Compare the same phone view rotated after 4 lines. Keep messages, caret and Send visible. Scroll draft to end only if already there on resize.'
  if len(cue+visual)<=LIMIT:cue+=visual
 if inline and cue and 'Arrow keys nudge.' in cue and 'Scene/slider' in cue and angular_edit(msg):
  visible=' Show part with slider.'
  compact=cue
  for old,new in [
   ('Try immediate Ctrl+Shift+Z x2: replay restore then typing.', 'Test immediate Ctrl+Shift+Z x2: restore then typing.'),
   ('Restore text editions together. Offer Undo.', 'Restore text editions jointly. Undo.'),
   ('No direct frame reads.', 'No frame reads.'),
   ('Save edits only, no preedit.', 'Save edits, no preedit.'),
  ]:
   if len(compact+visible)<=LIMIT:break
   compact=compact.replace(old,new)
  if len(compact+visible)<=LIMIT:cue=compact+visible
  specific=' Tab at 680x360. Fit model + slider.'
  focus=compact
  for old,new in [
   ('Escape/Tab/blur/cancel/lost capture restores pose and redo.', 'Escape/Tab/blur/cancel/lost capture restores pose+redo.'),
   ('Test restored Send & single-line Enter.', 'Test restored Send + 1-line Enter.'),
   ('Clamp pose, keep raw sum.', 'Clamp pose, sum raw.'),
   ('Sync tabs by project/field/part.', 'Sync tabs/project/field/part.'),
  ]:
   if len(focus+specific)<=LIMIT:break
   focus=focus.replace(old,new)
  if len(focus+specific)<=LIMIT:cue=focus+specific
 if inline and cue:
  # Only amend an interaction already selected by the router.
  extra=''
  if 'focused scene or angle slider' in cue and 'Arrow keys nudge.' in cue and angular_edit(msg.lower()):
   extra=' Tab at 680x360. Fit model + slider. Reserve control space before sizing the canvas and its wrapper. Keep captions off the artwork. Reveal both on keyboard focus without moving the page on drag or resetting zoom.'
  elif 'Keep drafts per room' in cue and 'caret and Send visible' in cue:
   extra=' At 680x360 fit a message + last draft line. Reserve composer row. Check icons. Keep jump button clear of messages and reactions.'
  if len(cue+extra)<=LIMIT:cue+=extra
  elif extra.startswith(' Tab at 680x360.') and len(cue)+len(specific_short := ' Tab at 680x360. Fit model + slider.')<=LIMIT:cue+=specific_short
  if extra or ('Fit model + slider.' in cue and 'Arrow keys nudge.' in cue):
   note=' Check small text contrast >=4.5:1. Keep visual hierarchy.'
   if len(cue+note)<=LIMIT:cue+=note
   else:
    # Retain the same undo order, remote-edit guard and recovery checks.
    short=' Small text 4.5:1+.'
    compact=cue
    for old,new in [
     ('Test immediate Ctrl+Shift+Z x2: restore then typing.', 'immediate Ctrl+Shift+Z x2: restore, typing.'),
     ('Preserve remote edits or stop.', 'Keep remote edits or stop.'),
     ('Sync tabs by project/field/part.', 'Sync tabs/project/field/part.'),
    ]:
     if len(compact+short)<=LIMIT:break
     compact=compact.replace(old,new)
    if len(compact+short)<=LIMIT:cue=compact+short
 return cue

def compose_guidance(msg,inline=False,script=None):
 base=_guidance(msg,inline,script)
 if not inline or not base or not chat_direction(msg,plan(msg)[0]):return base
 note=' Use dir=auto on the composer and each message body. Apply CSS unicode-bidi:plaintext per paragraph. Check RTL then LTR punctuation across Send.'
 if len(base+note)<=LIMIT:return base+note
 short=' Chat input and bodies: dir=auto, unicode-bidi:plaintext.'
 for a,b in [('For prose and chat, isolate native history for these two only. Both get one titled srcdoc iframe each per project.', 'Isolate prose and chat only, one titled srcdoc iframe each per project.'),
             ('For new UI, finish the visual draft and main flow first. Then test UX.', 'Draft new UI and main flow before UX checks.'),
             ('For new UI, implement the visual draft and primary flow first. For existing UI, start from the current design.', 'Preserve design. Draft new UI and main flow first.'),
             ('Keep the focal point, hierarchy and usable alternatives intact.', 'Keep hierarchy and alternatives.'),
             ('Then, before finishing, apply this when relevant. ', 'Then check UX. ')]:
  if len(base+short)<=LIMIT:break
  base=base.replace(a,b)
 return base+short if len(base+short)<=LIMIT else base


def angular_context(text):
 # Only strip a restriction whose object is clearly separate from the model.
 inert=r'(?:read[- ]only|view[- ]only|non[- ]?interactive)'
 ref=r'(?:(?:reference|audit|revision|event|activity|parts?|product|assembly|version|visitor|model|operator|design|status|price|stage|change|sample|project|gallery|chat) ){0,2}(?:lists?|drawings?|manuals?|legends?|logs?|labels?|tables?|scripts?|documents?|notes?|comments?|transcripts?|specifications?|specs?|diagrams?|blueprints?|metadata|history|text|instructions?|guides?|reports?|charts?|descriptions?|timelines?|checklists?|captions?|annotations?|sidebar|prices?)'
 text=re.sub(r'\b'+inert+r' (?:copy of (?:the )?)?'+ref+r'\b|\b'+ref+r' (?:is|are|remains?|must (?:be|remain)|should (?:be|remain)) '+inert+r'\b','reference',text)
 text=re.sub(r'\b(?:auto[- ]rotate (?:the )?camera|automatic rotation of (?:the )?camera|automatic camera rotation)\b','camera motion',text)
 return text

def constrained_turn(text):
 # Pair joint evidence with the edit that acts on it. A camera can coexist
 # with a movable part, so discard camera actions locally.
 axis=r'(?:axes|axis|axles?|bearings?|pins?|spindles?|shafts?|hinges?|pivots?|bolts?|hubs?|spines?|bindings?)'
 pivot=r'\b(?:about|around|along|on) (?:[\w-]+ ){0,3}'+axis+r'\b'
 degrees=r'\d+(?:\.\d+)?\s*(?:°|degrees?\b)'
 direct=r'\b(?:drag(?:s|ging)?|pull(?:s|ing)?|lift(?:s|ing)?)\b'
 command=r'\b(?:sets?|setting|adjust(?:s|ing)?|chang(?:e[sd]?|ing)|choos(?:e|ing)|controls?|edits?) (?:its |the |an? )?(?:opening|tilt|joint|hinge|fold) angle\b'
 ignore=r'\b(?:camera|photo|image|view(?:port|point|er)?|map|orbit|sun|light|spotlight|fov|canvas|timeline|dialog|window|menu|bookmark|page|settings|scrub|pan|zoom|scroll)\b'
 veto=r'\b(?:forbid(?:den|s)?|prohibit(?:ed|s)?|prevent(?:ed|s)?|illustration|diagram|film|clip of|not|never|cannot|can.t|won.t|don.t|no|without|disable\w*|avoid|impossible|automatically|automatic|animation|animate\w*|tutorial|video|recording|caption|instructions?|footage|screenshot|labelled|labeled|readonly|read.only|noninteractive|view.only|static (?:scene|render|poster|image)|shows? (?:an? |the )?(?:user|operator|person|hand)|watch|machine|called|titled|label reads|chapter|slide|sliding|slope|divider|ramp gradient)\b'
 # A degree value in an adjacent sentence needs its own motion or limit.
 travel=r'\b(?:travel|range|limits?|stops?|spans?|opens?|shuts?|folds?|swings?|tilts?|turns?|rotates?|goes from|runs from|through)\b'
 # Resolve contrast and a simultaneous camera action independently.
 text=re.sub(r'\bsun visor\b','visor',text)
 text=re.sub(r'\s+(?:but|while|whereas)\s+', '. ', text)
 chunks=re.split(r'[.!?;\n]+(?:\s+|$)',text)
 for i,part in enumerate(chunks):
  if not part or re.search(veto,part):continue
  # Require an actual operation rather than words in a description.
  if re.search(r'\b(?:reads?|states?|says?|depicts?|shows?|tooltip|menu|logo|movie|still render|picture of|painting of|photo of)\b',part):continue
  if re.search(direct,part) and re.search(pivot,part) and not re.search(ignore,part) and re.search(r'\b(?:turns?|pivots?|swivels?|rotates?)\b',part):return True
  for clause in re.split(r',\s+|\s+(?:and|but|then)\s+',part):
   # A fold angle distinguishes a physical map from a map viewport.
   if 'fold angle' in clause:clause=re.sub(r'\bmap\b','sheet',clause)
   if re.search(ignore,clause):continue
   if re.search(command,clause):return True
   if re.search(r'\b(?:adjust|set|change) the angle of (?:[\w-]+ ){0,2}hinged\b',clause):return True
   if re.search(r'\b(?:tilted|folded|swung|turned|rotated) (?:from|through|up to|by)\b',clause) and re.search(degrees,clause) and re.search(r'\b(?:using|via|with|by dragging)\b',clause):return True
   if re.search(r'\b(?:files?|folders?|thumbnails?|threads?|tabs?|links?|messages?|attachments?|chats?)\b',clause):continue
   if not re.search(direct,clause):continue
   if re.search(r'\b(?:drag(?:ging)?|pull(?:ing)?) (?:(?:a|the|each|either|both|left|right|top|bottom|outer|inner|side|hinged) ){0,3}(?:flaps?|panels?|wings?|leaves|leaf) (?:independently )?(?:about|around) (?:(?:its|their|the|a|own|horizontal|vertical|central|diagonal) ){0,3}(?:folds?|fold lines?|creases?)\b',clause):return True
   if re.search(r'\b(?:pull|drag)\w* (?:[\w-]+ ){1,7}to (?:rotate|swivel|pivot) (?:the |an? |it\b)',clause):return True
   if re.search(pivot,clause) and (not re.search(r'\balong\b',clause) or re.search(r'\b(?:open|shut|fold|swing)\b',clause)):return True
   if re.search(r'\bset its angle\b',part) and re.search(degrees,' '.join(chunks[max(0,i-1):i+1])):return True
   if not re.search(r'\b(?:open|shut|close|turn|swivel|pivot|fold|tilt|rotate|swings?|lift)\b',clause):continue
   for nearby in chunks[max(0,i-1):i+2]:
    if re.search(veto,nearby) or re.search(ignore,nearby):continue
    if re.search(pivot,nearby):return True
    if re.search(degrees,nearby) and (nearby==part or re.search(travel,nearby)):return True
 return False

def angular_edit(text):
 # Text quoted as UI content does not instruct the viewer. Preserve
 # quoted product names and instructions outside the attributed string.
 text=re.sub(r'\b(?:saying|says|reads|reading|sentence|words|message|caption|label|example|text|phrase|comment|quote|title|copy)\s*[:=]?\s*(?:"[^"]*"|“[^”]*”|‘[^’]*’|\x27[^\x27]*\x27)', 'content',text)
 text=angular_context(text)
 # Camera orbit and passive spin are not angular edits.
 if has(r'read.only|view.only|noninteractive|automatic rotation|auto.rotate|turntable animation',text):return False
 text=re.sub(r'\b(?:drag (?:the |a |an )?(?:[\w-]+ )?(?:vane|slat|blade|panel|arm|part|door|leaf|wing) to (?:set|adjust|change) its angle|(?:adjust|set|change) the angle of (?:the |each |a |an )?(?:hinged |swivelling )?(?:panels?|leaves|slats?|doors?|arms?|blades?|joints?)|drag (?:the )?(?:free )?end of (?:each |a |the )?(?:arm|leaf|blade|panel) to rotate it)\b',lambda m:m[0] if has(r'camera|map|model|view|picture|photo|image|light|slider|label|handle|sphere|globe',m[0]) else 'rotate the part',text)
 # Normalize direct manipulation and passive permissions before the existing
 # negation and object checks. Keep the surrounding clause for either veto.
 leaf=r'(?:arms?|flaps?|(?:roof )?vents?|mirrors?|vanes?|fins?|slats?|louv(?:er|re)s?|panels?|doors?|gates?|shutters?|blades?|wings?|joints?|leaves|leaf|screens?|reflectors?)'
 which=r'(?:(?:an?|the|each|any|either|both|two|three|individual|single|selected|hinged|left|right|each of the) ){0,3}'
 pin=r'(?:hinges?|axes|axis|pins?|pivots?|posts?|shafts?|axles?|spindles?|hubs?)'
 mount=r'(?:(?:an?|the|its|their|each) )?(?:(?:own|long|longitudinal|central|shared|short|fixed|horizontal|vertical|rear|front|local|side|individual|main|common|offset|parallel) ){0,3}'+pin
 edge=r'(?:(?:the|its|their|an?) )?(?:(?:front|rear|lower|upper|bottom|top|outer|inner|free|leading|trailing) )?(?:edges?|tips?|corners?|handles?)'
 explicit=[
  r'tilt(?:s|ing)? '+which+leaf+r' by (?:dragging|pulling) (?:it|them|'+edge+r')',
  r'drag '+edge+r' of '+which+leaf+r' to (?:tilt it|(?:set|change|adjust) its angle)',
  r'drag '+which+leaf+r' by '+edge+r' to tilt it',
  r'(?:allow|let) '+which+leaf+r' (?:to )?(?:pivot|rotate|swivel|tilt|twist) (?:around|about|on) '+mount,
  which+leaf+r' (?:can |should )?(?:pivot|rotate|swivel|tilt|twist) (?:around|about|on) '+mount+r' (?:as|when) (?:i|we|users?) drag',
  r'(?:tilts?|twists?) '+which+leaf+r' along '+mount+r' (?:with (?:a )?drag|by dragging)',

  r'(?:drag|dragging) '+which+r'(?:(?:outer|inner) )?'+leaf+r' (?:independently )?(?:open(?: and (?:shut|close[ds]?))? |closed? )?(?:around|about|on) '+mount,
  r'drag '+which+leaf+r' of (?:the|an?) [\w-]+ to (?:change|adjust|set) its angle',
  r'(?:set|adjust|change) (?:the angle of '+which+leaf+r'|'+which+leaf+r' angle) by dragging (?:it|them)',
  r'move '+which+leaf+r' through (?:a |an )?(?:quarter|half|full) turn',
  leaf+r' (?:can|may) (?:each )?be (?:rotated|tilted|swivelled|swiveled) (?:around|about|on) '+mount,
  r'(?:tilt(?:s|ing)?|twist(?:s|ing)?|swivel|pivot|rotate) '+which+leaf+r' (?:around|about|on) '+mount,
  r'(?:chang(?:e|ing)|set(?:ting)?|adjust(?:ing)?) the angle of '+which+leaf
 ]
 text=re.sub(r'\b(?:'+'|'.join(explicit)+r')\b','rotate the part',text)
 text=re.sub(r'\b(?:rotating|turning|swivelling|swiveling) automatically\b','automatic movement',text)

 verb=r'(?:rotate|turn|swing|swivel|spin|pivot|rotating|turning|swivelling|swiveling)'
 noun=r'(?:parts?|vanes?|meshes|panels?|objects?|screens?|doors?|joints?|wings?|arms?|slats?|leaves|blades?|gears?|fixtures?|components?|pieces?|handles?|blocks?|props?|mirrors?|hinges?)'
 axis=r'(?:post|pin|pivot|hinge|axis|joint|shaft|axle|spindle|hub)'
 for m in re.finditer(r'\b'+verb+r' (?:(?:an?|the|its|these|those|each|either|selected|individual|their|my|our|left|right|upper|lower|blue|green|red|two|three|four|both|hinged) ){0,4}(?P<item>[\w-]+)',text):
  before=text[max(0,m.start()-90):m.start()]
  if re.search(r'\b(?:print|display|show|write|render)(?: the)? (?:words|phrase|text|message|instruction|instructions)[: ]+[\x22\x27“‘]?$',before):continue
  if re.search(r'\b(?:controllers?|motors?|actuators?|timers?|robots?|automation|simulation|software) (?:will |can |must |should |may |automatically )*$',before):continue
  after=text[m.end():m.end()+90]
  if re.search(r'\b(?:nobody|no one|neither|cannot|never|forbid(?:den|s)?|prohibit(?:ed|s)?|illustration of|diagram of|prevent|do not allow|film of|video of|footage of|animation of)(?: [\w-]+){0,5} $',before):continue
  if re.search(r'\b(?:says?|saying|reads?|reading|captioned|titled|labelled|labeled|display(?:ing)?|show(?:ing)?|print(?:ing)?)\s*[:=]?\s*[\x22\x27“‘]$',before):continue
  if re.search(r'\b(?:how to|instructions? to|caption reads|text reads|panel says|caption says|label reads|button reads|sign says|only (?:the )?(?:motor|engine|simulation|machine|clock|timer|controller) (?:can|may|will)) [\x22\x27“‘]?$',before):continue
  if re.search(r'\b(?:no|without|never|disable|cannot|not|avoid|auto|automatically|don.t|prevent|animate|animation of|video of)(?: [\w-]+){0,4} $',before):continue
  if re.search(r'\b(?:clip of|recording of|caption instructs?|footage of|video of|instructions? for)(?: [\w-]+){0,7} $',before):continue
  item=m['item']
  if has(r'view|scene|model|camera|viewport|canvas|image|photo|page|map|globe|sky|around|about|on|through|off|to|in|the|a|an',item):continue
  if re.match(r' (?:automatically|when the simulation|as an animation|on a loop|on a schedule|off|on and off|on or off|on$|to (?:orbit|pan|inspect)|(?:around|about) (?:the )?(?:camera|view)|automatically|on load|on a timer)',after):continue
  if m[0].startswith('turn ') and re.match(r' on(?:[.,;!?]|$)',after):continue
  if re.fullmatch(noun,item) or re.match(r' (?:around|about|on) (?:[\w-]+ ){0,4}'+axis+r'\b',after):return True
 return constrained_turn(text)

def scene_text_restore(msg):
 text=' '.join(msg.lower().split())
 text=re.sub(r'(?:says?|reads?|captioned|labelled|labeled)\s*[:=]?\s*["“][^"”]*["”]','',text)
 writing=r'(?:texts?|copy|manual|descriptions?|captions?|essays?|scripts?|notes?|instructions?|prose|articles?|documents?|booklets?|manuscripts?|writing|introductions?|drafts?|chapters?|stories|paragraphs?|headlines?|labels?|passages?|summaries|briefings?|catalogue)'
 if not re.search(r'\b'+writing+r'\b',text):return False
 if re.search(r'\b(?:no|nobody|without|omit|skip|never|disable|exclude|cannot|do not|does not|don.t|doesn.t|not allowed to)\b[^.;!?]{0,44}\b(?:versions?|editions?|history|restor\w*|rollback|revert\w*)\b|\b(?:read[ -]only|view[ -]only|(?:viewing|preview|comparison|inspection|compare|browse) only|only (?:compare|view|browse|inspect)|without rolling back)\b',text):return False
 history=r'(?:editions?|versions?|revisions?|version history|revision history|prior drafts?|earlier drafts?)'
 for part in re.split(r'[.;!?]',text):
  if not re.search(r'\b'+history+r'\b',part):continue
  if re.search(r'\b(?:3d|cases?|software|plugins?|downloads?|releases?|limited editions?|mesh(?:es)?|camera|poses?|models?|orientation|materials?|assembly|geometry|cart|messages?|chat history|files?)\b',part) and not re.search(r'\b(?:editions?|versions?|revisions?) of (?:the |those |both |two |their |these |our |your |my |editable )*'+writing+r's?\b',part):continue
  if re.search(r'\b(?:restor(?:es?|ed|ing)|recover(?:s|ed|ing)?|load(?:s|ed|ing)? (?:a |the )?(?:previous|earlier|older)|rollback|roll(?:s|ed|ing)? back|bring(?:s|ing)? back|revert(?:s|ed|ing)?)\b',part) or re.search(r'\b(?:saved versions|version history|revision history)\b',part) and re.search(r'\b(?:edit|editable|writing|write|draft)\b',text):return True
 return False


def independent_edits(msg,cue):
 text=' '.join(msg.lower().split())
 if not re.search(r'\b(?:local\s*storage|indexeddb|browser storage|across tabs|multiple tabs|two tabs)\b',text):return cue
 if re.search(r'\b(?:single[ -]tab only|one tab only|session[ -]only|ephemeral|private mode|(?:no|without|never|avoid|disable|do not|don.t|cannot|mustn.t|skip)\b[^.;!?]{0,35}\b(?:local\s*storage|indexeddb|browser storage|persist\w*|stor\w*|sav\w*|tabs?|sync\w*))\b',text):return cue
 advice=' Sync tabs by project, field and part key. Local Undo only. Preserve remote edits or stop. Reopen both.'
 if len(cue)+len(advice)<=LIMIT:return cue+advice
 original=cue
 for old,new in [
  ('Use distinct names for storage and projection. Match uniform precision.', 'Distinct storage/projection names. Match precision.'),
  ('Test single-line Enter and Send separately on unchanged restored drafts.', 'Test restored drafts via single-line Enter and Send separately.'),
  ('Isolate native prose/chat Undo per field and project via titled srcdoc iframe.', 'Isolate native Undo per field/project via titled srcdoc.'),
  ('Bind Send clicks directly in sandboxed forms.', 'Bind sandbox Send directly.'),
  ('Group repeats to keyup despite slider changes. Separate taps.', 'Group repeats to keyup across slider changes. Split taps.'),
  ('Save changes only. Skip preedit. Keep competing drafts. Never revive superseded drafts.', 'Save changes except preedit. Keep conflicts, retire stale drafts.'),
  ('Resize: reproject the grip with offset. Test axial and oblique arcs.', 'Resize reprojects grip + offset. Test axial/oblique arcs.'),
  ('Retire history on local or remote Send. Keep later edits.', 'Retire sent history across tabs. Keep later edits.'),
  ('Unwrap signed angle deltas. Clamp pose, keep raw drag total.', 'Unwrap signed angles. Clamp pose, keep raw total.'),
  ('Avoid scene/label overlap on desktop, split and phone.', 'No label overlap desktop/split/phone.'),
  ('Distinguish projection/storage names.', 'Distinct projection/storage IDs.'),
  ('Save edits only. Skip preedit. Protect competing drafts.', 'Save edits except preedit. Keep rival drafts.'),
  ('Owner commits on up. Escape, Tab away, blur, cancel or lost capture restores pose and redo. Ignore late release.', 'Owner up commits. Escape/Tab/blur/cancel/lost capture restores pose and redo. Ignore late up.'),
  ('Bind Send click directly. Test restored Send & single-line Enter. Honor multiline/IME.', 'Bind Send click. Test restored Send & one-line Enter. Honor IME.'),
  ('Keep pose and chat. Keep focus.', 'Keep pose/chat. Keep focus.'),
  ('Send A, type B, undo to empty and again. Redo only B.', 'Send A, type B, Undo past empty. Redo B only.'),
  ('Keep grab offset. Raycast pivot plane.', 'Raycast pivot plane, keep offset.'),
  ('Shift-drag if free: 4px/degree. Rebase on toggle.', 'Free Shift-drag 4px/degree. Rebase toggle.'),
  ('Reproject grip on resize.', 'Resize reprojects grip.')]:
  cue=cue.replace(old,new)
  if len(cue)+len(advice)<=LIMIT:return cue+advice
 return original




def angular_checks(matched,detail):
 cue=('UX Instinct - Design first. Keep UI. Check startup, phone fit. Use distinct names for storage and projection. Match uniform precision. Size first. '
      'Pick visible geometry. Separate orbit. Turn on fixed pivot. '
      'Keep grab offset. Raycast turn plane. Unwrap signed angle deltas. Clamp pose, keep raw drag total. Guard near pivot. Edge-on, lock drag perpendicular to projected axle. '
      'Resize: reproject the grip with offset. Test axial and oblique arcs. Shift-drag if free 4px/degree. Rebase on toggle. '
      'Owner commits on up. Escape, Tab away, blur, cancel or lost capture restores pose and redo. Ignore late release. '
      'Focus picked part. Arrow keys nudge. Group repeats to keyup despite slider changes. Separate taps. Ctrl/Cmd+Z, Shift redo: focused scene or angle slider. Ignore typing and IME.')
 if matched & {'chat','outbox'}:
  cue+=' Prefix SVG IDs and JS helpers. Bind Send clicks directly in sandboxed forms. Test single-line Enter and Send separately on unchanged restored drafts. Respect multiline and IME. Isolate native prose/chat Undo per field and project via titled srcdoc iframe. Match style and Tab order. Check postMessage source. Avoid direct frame reads. Type both, undo prose only. Save changes only. Skip preedit. Keep competing drafts. Never revive superseded drafts. Send once per revision. Retire history on local or remote Send. Keep later edits.'
  if 'outbox' in matched:cue+=' Clear on durable queue commit. Retry by ID on reconnect.'
  if '--files' in detail:cue+=' Use real file picker per draft.'
  if '--thread' in detail:cue+=' Follow reply IDs and restore scroll.'
 return cue


def _guidance(msg,inline=False,script=None):

 if inline:

  matched=set()
  ids,body,scene,detail=plan(msg,matched=matched)
  if not set(ids)&{'chat','outbox'} and writing_with_chat(msg,['chat']):
   # Re-run the normal router for an explicit conversation with a recipient.
   normalized=re.sub(r'\bchatting (?:with|in)\b','chat with',msg,flags=re.I)
   normalized=re.sub(r'\bmessage (?=(?:the|my|our|their|a|an) [\w-]+\b)','chat with ',normalized,flags=re.I)
   if normalized!=msg:
    other=plan(normalized)
    if set(other[0])&{'chat','outbox'}:ids,body,scene,detail=other

  if not ids:return ''
  # Render caps the selected topics. Use the original hits to keep an editable
  # scene and its conversation together even when a media topic ranked higher.
  if scene and 'manipulation' in matched and not matched & {'chat','outbox'} and re.search(r'\b(?:and|can|let them) message (?:the|a|our|their) [\w-]+\b',msg,re.I):
   # Validate the recipient phrasing against the normal conversation router.
   normalized=re.sub(r'\bmessage (?=(?:the|a|our|their) [\w-]+\b)','chat with ',msg,flags=re.I)
   other=set()
   _,_,_,flags=plan(normalized,matched=other)
   if 'chat' in other:
    matched.update(other & {'chat','outbox'})
    detail=flags
  if scene and angular_edit(' '.join(msg.lower().split())):
   cue=angular_checks(matched,detail)
   if scene_text_restore(msg):
    cue=('UX Instinct - Design first. Check startup. Avoid scene/label overlap on desktop, split and phone. Distinguish projection/storage names. Match precision. Size first. '
         'Pick visible geometry. Separate orbit. Keep grab offset. Raycast pivot plane. Unwrap signed angles. Clamp pose, keep raw total. Guard pivot. Edge-on lock perpendicular to projected axle. Reproject grip on resize. Shift-drag if free: 4px/degree. Rebase on toggle. '
         'Owner commits on up. Escape, Tab away, blur, cancel or lost capture restores pose and redo. Ignore late release. Focus picked part. Arrow keys nudge. Group repeats to keyup. Ctrl/Cmd+Z, Shift redo in scene or slider. Ignore typing and IME. '
         'Clone both texts. Archive edits first. Restore text editions together. Offer Undo. Keep pose and chat. Keep focus. Undo local typing first, then BOTH texts from either field. Keep typing history per edition. Test immediate Ctrl+Shift+Z twice to replay restore then typing. Reopen.')
    if matched & {'chat','outbox'}:
     cue+=' Prefix SVG IDs. Bind Send click directly. Test restored Send & single-line Enter. Honor multiline/IME. Native Undo per field/project. Styled titled srcdoc. Check postMessage source. Avoid direct frame reads. Save edits only. Skip preedit. Protect competing drafts. Send once per revision. Retire sent history across tabs. Keep later edits. Send A, type B, undo to empty and again. Redo only B.'
     if 'outbox' in matched:cue+=' Clear on durable enqueue. Retry by ID online.'
     if '--files' in detail:cue+=' Real file picker per draft.'
     if '--thread' in detail:cue+=' Keep reply IDs and scroll.'
   if len(cue)<=LIMIT:return independent_edits(msg,cue)
  if scene and 'manipulation' in matched and matched & {'chat','outbox'} and set(detail)<={'--files','--thread'}:
   raw=' '.join(msg.lower().split())
   if has(r'drag(?:ging|gable|ged|s)?|mov(?:e[ds]?|ing|able)|reposition(?:ing|ed|able|s)?|place[ds]?|arrange[ds]?|slid(?:e[ds]?|ing)|rearrange[ds]?|translat(?:e[ds]?|ing)',raw) and not has(r'read.only|view.only|(?:never|cannot|disable|avoid|no|without|not) (?:\w+ ){0,3}(?:drag\w*|mov\w*|place\w*|reposition\w*)',raw):
    cue=('UX Instinct - Design first. Preserve styling. Finish the main flow first. Use existing controls. Check short and narrow layouts for overlapping labels. '
         'Separate scene, camera and text history per project. Only the grabbing pointer moves the object. Release commits one changed pose. Escape, focus leaving the scene (Tab too), cancel or lost capture restores pose and keeps redo. Ignore late release. On resize remap last pointer before move/up. Test 2px after orbit and resize. '
         'Focus a picked object. Arrow keys nudge in screen axes. Group repeats per press. Ctrl/Cmd+Z and Shift redo only in scene focus. Never intercept typing or IME. '
         'Isolate history per field and project. Native undo can cross fields. Type prose, then chat, refocus prose and undo/redo only prose. Test browser Undo and shortcuts separately. Keep the draft unchanged. Save only changed fields. Preserve newer edits on switch, reload and tab close. Never persist preedit. Keep competing drafts selectable after reopening. '
         'Send once per project and draft revision. Retire sent history even on remote Send. Keep later typing and intentional repeats.')
    if 'outbox' in matched:
     cue+=' Clear only after durable queue commit. Respect Offline until reconnect. Retry with the same ID.'
    if '--files' in detail:cue+=' Keep picked files per draft. Use a real file picker.'
    if '--thread' in detail:cue+=' Follow reply IDs to exact messages and back to the same offset.'
    assert len(cue)<=LIMIT
    return cue


  tested=({'versions','editor','edits'},{'chat','outbox'},{'manipulation','media'},{'edits','manipulation','media'})

  # Separate prose and messaging fields can share a native undo stack.

  if ('locale' in ids and chat_direction(msg,ids) and not re.search(r'\b(?:currenc\w+|exchange rates?|money|date formats?|time zones?|localized prices?|invoices?|payments?|locale switch\w*)\b',msg,re.I)):
   writing_ids=[i for i in ids if i!='locale']
   if not detail and not scene and writing_with_chat(msg,writing_ids):
    return field_guidance(msg,writing_ids,STAGE.split('Then, before finishing, load local interaction checks')[0])
  # A display-only chart can coexist with the two working text fields.
  if ('charts' in ids or ('charts' in matched and {'editor','chat','outbox'}<=set(ids))) and not detail and not scene and not has(r'drill[- ]?down|interactive|chart (?:builder|editor|designer|controls?)|zoom(?:able)?|brush|draggable|filter(?:s|ing)?|editable (?:[a-z-]+ ){0,2}charts?|(?:configure|edit|build|draw|export|customize) (?:the |a )?(?:[a-z-]+ ){0,2}charts?',msg.lower()):
   writing_ids=[i for i in ids if i!='charts']
   if writing_with_chat(msg,writing_ids):
    base=field_guidance(msg,writing_ids,STAGE.split('Then, before finishing, load local interaction checks')[0])
    note=' Label chart axes and units. Keep values readable without hover.'
    if len(base+note)<=LIMIT:return base+note
  mixed=not detail and not scene and mixed_history(msg,ids)
  if not mixed and not detail and not scene and writing_with_chat(msg,ids):
   return field_guidance(msg,ids,STAGE.split('Then, before finishing, load local interaction checks')[0])

  if mixed or (not detail and set(ids) in tested and ('media' not in ids or scene)):

   stage=STAGE.split('Then, before finishing, load local interaction checks')[0]

   cue=fallback(ids)

   if 'outbox' in ids:

    cue+=' If a room draft changes in another tab during composition, cancel adopts the newer draft without writing. On confirmation keep both drafts per room. Even after ALL tabs close, a new tab must discover both without the old session ID. Show a quiet draft switch by the composer only on conflict. Never send either automatically.'

   if 'editor' in ids:

    cue+=' Save only the changed document. Never flush a stale collection on switch or close. Preserve newer edits from other tabs.'

   if 'manipulation' in ids:

    cue=('Only the grabbing pointer moves or commits an object. Release makes one undo step. '

         'Escape, cancel, capture loss or blur restore pose and keep redo. '

         'Use Ctrl/Cmd+Z and Shift+Ctrl/Cmd+Z outside text inputs. Keep camera separate. Reuse existing UI. Check phone, split pane and desktop. Avoid tight tracking, clipped labels and overlapping text. Measure canvas labels. Try spots off objects before hiding. Move hit areas too. Check overlay text contrast over light and dark views.')

    cue+=' Show grab only over movable geometry and grabbing only during a drag.'

    cue+=local_layout_recovery(msg)
    cue+=' On canvas shift/resize remap last pointer to floor before move/up. Keep pose. Test release with no motion, then 2px.'
    if object_rows(msg):

     cue+=' Make existing object names focusable buttons. Focus by Tab, row or canvas click. Arrow keys nudge selection. Only focused item or canvas. Ignore camera buttons. Test render and picking at 568x320. Small steps in screen axes. Undo repeated keydowns until keyup, blur or focus change together. Repeat same key/item only. Never start a move on repeat. Separate taps undo separately. Leave native inputs alone.'

   if mixed:

    isolated=(re.search(r'\bstandalone\b',msg,re.I) and re.search(r'\btextareas?\b',msg,re.I)

              and re.search(r'\bhtml\b',msg,re.I)

              and not re.search(r'\b(?:i?frames?|srcdoc|contenteditable|prosemirror|tiptap|codemirror|monaco|shadow dom)\b',msg,re.I))

    if isolated:

     cue=('Keep native typing. Scope undo and redo to the focused field per room, even with empty history. '

          'Browser Undo can target the last edited field despite focus. '

          'For standalone textarea workspaces, isolate native history with a titled inline srcdoc iframe per field and room. '

          'Match typography and sizing, label each textarea and preserve Tab order. Support opaque sandbox origins via postMessage checked by source, no parent DOM access. '

          'Keep native composition, selection and grouping. Test browser commands as well as Ctrl/Cmd+Z and redo. '

          'Test editing notes then chat, undo notes first without changing chat or focus. Use distinct text controls per project and field. '

          'Retire the old composer on successful send. Never reuse a textarea across rooms. '

          'Test undo then redo after switching. No text may cross rooms or revive sent drafts. '

          'Autosave only changed notes and per-room drafts. Exclude IME preedit. '

          'Queue once by room and draft revision. Keep newer typing and intentional repeats. '

          'Check that Offline stays off until reconnect.')

    else:

     cue=('Keep native typing. Scope undo and redo to the focused field per room, even with empty history. '

          'Browser undo can jump fields. Track grouped changes and selections locally. Handle Ctrl/Cmd+Z, Shift redo and historyUndo/Redo outside composition. '

          'Test editing notes then chat, undo notes first without changing chat or focus. Use distinct text controls per project and field. '

          'Retire the old composer on successful send. Never reuse a textarea across rooms. '

          'Test undo then redo after switching. No text may cross rooms or revive sent drafts. '

          'Autosave only changed notes and per-room drafts. Exclude IME preedit. '

          'Queue once by room and draft revision. Keep newer typing and intentional repeats. '

          'Check that Offline stays off until reconnect.')

    if re.search(r'\blocal\s?storage\b',msg,re.I) and not re.search(r'\b(?:no|without|avoid|disable|never use|do not use) (?:any )?local\s?storage\b',msg,re.I):

     history=('Use a titled srcdoc iframe per field per room for native undo. Match typography and sizing. Label textareas, preserve Tab order and check postMessage source in opaque sandboxes. ' if isolated else 'Keep grouped changes and selections locally. ')

     cue=('Use distinct text controls. Scope undo and redo to the focused field per room, including empty history. '

          +history+'Check browser commands and Ctrl/Cmd+Z with Shift redo. Keep native selection and composition. '

          'Exclude IME preedit. Use addEventListener for compositionend and save confirmed input immediately without waiting for blur. '

          'Across tabs persist only changed room and field keys, never whole state even on close. Store each message by unique ID. '

          'Send only the visible draft revision from press or keyboard activation. Never swap a nonempty draft on blur or between pointerdown and click. '

          'Retire its composer after success. Clear only that revision. Persist latest unsent text by stable room ID, never session or tab ID. Preserve newer revisions. Close all tabs and verify drafts in a fresh tab. '

          'Queue once per room and revision. Allow intentional repeats. Test offline reconnect and a held click. No text may cross rooms or revive sent drafts.')

     if not re.search(r'\b(?:(?:no|without|disable|omit|exclude|avoid|never|no need for|do not|don.t) (?:a |any |allow |support |include |a way to |the ability to )?(?:saved versions|version history|restor\w*|earlier versions|rollback|revert\w*)|(?:view|preview|read)[ -]only|cannot (?:be )?restor\w*|(?:history|versions?) (?:is |are )?(?:for )?(?:viewing|preview|reference|inspection) only|only (?:allow )?(?:view|preview|inspect)\w* (?:older |prior |earlier |saved |the )?(?:versions?|history)|(?:do not|don.t|never|without|no|avoid|exclude|omit) (?:add |include |offer |implement |show |provide |create |support )?(?:a |the |any )?(?:restore|restoring|revert|rollback|roll back)\w*)\b',msg,re.I):

      cue=('Use distinct text controls. Scope undo and redo to the focused field per room, even with empty history. '+history+

           'Test browser undo and Ctrl/Cmd+Z with Shift redo. Keep selection. Exclude IME preedit. On compositionend via addEventListener save confirmed text before blur. '

           'Preview versions. Archive current notes before restoring in one undoable edit. Reopen and verify both versions and untouched chat. '

           'Across tabs persist changed field keys only, even on close. Use a unique ID per message. '

           'Send only the visible draft revision at press or keyboard activation. Never replace nonempty drafts on storage events, blur or pointerdown through click. '

           'On success retire composer and clear only that revision. Persist latest unsent text by stable room ID, never session or tab ID. Keep newer revisions. Close all tabs. Verify drafts in a fresh tab. '

           'Queue once per room and revision. Allow intentional repeats. Test offline reconnect and a held click. Never mix rooms or revive sent drafts.')

   if 'srcdoc' not in cue and 'Archive current notes' in cue and 'On success retire composer' in cue:
    update='Use distinct text controls. Prefix SVG IDs. Test startup, first keystroke per field and Send. Guard empty history before grouping. Scope Undo and Redo to focused field per room. Keep selection. Skip IME preedit. On compositionend via addEventListener save confirmed text before blur. Preview versions. Archive current notes before restore. Make restore one undoable edit. Ctrl/Cmd+Z and redo from either field change BOTH texts. Offer Undo after restore. Reopen both versions with untouched chat. Persist changed keys only. Send once per room and visible draft revision at pointerdown or keyboard activation. Protect nonempty drafts on storage events and through click. On durable enqueue clear only that draft and its Undo immediately. Keep newer revisions. Test offline A, type B, reconnect, send B. Expect A then B. Retyping gets a unique ID. Never revive sent drafts. Close all tabs and verify drafts by stable room ID, never session or tab ID, in a fresh tab.'
    if len(stage+'Then, before finishing, apply this when relevant. '+update+' Keep the focal point, hierarchy and usable alternatives intact.')<=LIMIT:cue=update
   if 'On canvas shift/resize' in cue:
    return 'UX Instinct - Design first. Follow the brief and design skill. Draft new UI and main flow before UX checks. '+cue+' Keep the focal point, hierarchy and usable alternatives intact.'
   return (stage+'Then, before finishing, apply this when relevant. '+cue

           +' Keep the focal point, hierarchy and usable alternatives intact.')

 if inline and 'manipulation' in ids and object_rows(msg) and set(ids)<={'picking','selectiontree','manipulation','media','edits','framing'}:
  base=deferred(msg,script)
  if base:
   return base+' Make placed objects keyboard selectable. Preserve tree navigation. Arrow keys nudge only when the scene has focus. Group a hold as one Undo, separate taps individually. Keep camera and selection out of move history. Leave text inputs alone.'+local_layout_recovery(msg)

 # Reuse the bounded checks, including the original order and any scene details.
 if inline and SCOPED_ACTIONS.intersection(ids) and body.startswith(CORE):
  lead=('UX Instinct - Design first. Follow the brief and design skill. Draft new UI and the primary flow first. '
        'Then check only existing actions. Preserve the resting layout, content, renderer and storage keys. '
        'Reuse accessible controls. Test startup and success. Simulate failures only in tests.')
  cue=lead+body[len(CORE):]
  if len(cue)<=LIMIT:return cue
 return deferred(msg,script)



def hook(msg,inline=False):

 text=guidance(msg,inline)
 # Inline hooks can run from a standalone checkout. Resolve a deferred
 # selection here without asking the agent to execute a project-local file.
 if inline and text.startswith(STAGE):
  text=plan(msg)[1]

 return {'hookSpecificOutput':{'hookEventName':'UserPromptSubmit','additionalContext':text}} if text else {}



def prepare(msg,inline=False):

 extra=guidance(msg,inline,str(HERE/'route.py'))

 return msg+('\n\n'+extra if extra else '')

if __name__=='__main__':

 mode=sys.argv[1] if len(sys.argv)>1 else 'hook'

 if mode in ('hook','hook-inline'):

  payload=json.load(sys.stdin)

  out=hook(payload.get('prompt',''),mode=='hook-inline')

  if out:print(json.dumps(out))

 elif mode=='checks':

  keys=[x for x in sys.argv[2:] if x not in ('--scene','--thread','--files')]

  if not keys or len(keys)>4 or not set(keys)<={e['id'] for e in library()}:raise SystemExit('Expected 1-4 topic IDs')

  print(render(keys,'--scene' in sys.argv,detail=sys.argv[2:])[1])

 elif mode=='preview':

  print(json.dumps(select(sys.stdin.read()),ensure_ascii=True))

 elif mode=='inline':

  print(hook(sys.stdin.read(),True).get('hookSpecificOutput',{}).get('additionalContext',''))

 else:raise SystemExit('Choose hook, hook-inline, checks, preview or inline')
