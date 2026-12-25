"""Selector fragment. Injected into the standalone route.py during the build."""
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
 chat=r'chat|messag(?:ing|es?|er)|messenger|conversations?|team inbox|group inbox|team channels?|group members|group dms?'
 if has(chat,text) and not has(r'message broker|queue depth|service bus|message bus|error message|validation message|message of the day',text):
  if related(r'(?:team|shared|group|staff) inbox|channels?',r'channels?|exchange (?:notes|messages)|reply|threads?|discuss|communicate'):
   include('chat')
  if requested(r'no (?:signal|connection|service)|without (?:a |an )?(?:connection|signal|internet)|intermittent (?:connection|service|connectivity)|unreliable (?:connection|internet|network)|(?:network|connectivity|connection) (?:cuts? out|drops?|flaky|issues)|(?:lose|loses|losing|lost) (?:the )?(?:connection|signal|internet)') or related(r'messages?|send|sends|sent|deliver(?:y|ed)?',r'twice|duplicat(?:e|ed|es)|double send|resend|retry'):
   include('outbox')
  if related(r'(?:send|copy|pass|share|forward) (?:a |the |this |an? existing )?(?:post|message|excerpt|note|reply)',r'(?:room|thread|group|channel|conversation) (?:to|into) another|(?:to|into|with) (?:a different|another|a second|other) (?:room|thread|group|channel|conversation)'):
   include('forwarding')
  if requested(r'(?:retract|recall|take back|correct|withdraw|amend) (?:what|something) (?:i|we|they|you) (?:just |already )?(?:sent|posted|wrote)'):
   include('correction')
 doc=r'manuscript|chapter|document|paragraphs?|passages?|essay|article|contract|collaborative writing|prose|word processor'
 if has(doc,text):
  if requested(r'mark ?up (?:a |the |an )?(?:chapter|manuscript|document|passage|paragraph|contract)|(?:accept|reject|approve|dismiss|propose|review) (?:each |individual |the |suggested |pending )?(?:edits?|changes?|revisions?)|(?:leave|add|attach|place|pin) (?:a |an |inline )?(?:notes?|comments?|feedback|annotations?) (?:on|to|beside|against) (?:a |the |specific |selected |highlighted ){0,3}(?:passages?|paragraphs?|text|sentences?|phrases?|selections?)') or related(r'comments?|suggestions?|annotations?',r'wrong (?:paragraph|place|sentence|passage|text)|(?:drifts?|moves?|jumps?) (?:after|when|to)'):
   include('reviewedits')
  if requested(r'revision history|previous drafts?|earlier revisions?|compare drafts?'):include('versions')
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

