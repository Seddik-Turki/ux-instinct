"""Candidate additions to the existing contextual function. Keep runtime dependency-free."""
 if requested(r'(?:editing|suggestion|suggesting) mode') and has(r'suggestions? mode|suggesting mode',text) and has(r'editor|writing|document|authors?|manuscript|draft',text):
  include('reviewedits')
 if has(chat,text):
  if related(r'chat|messages?|posts?|repl(?:y|ies)',r'(?:duplicated?|duplicates|duplicating|delivered twice|posted twice|sent twice|double posted|double posted|double sent)'):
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
