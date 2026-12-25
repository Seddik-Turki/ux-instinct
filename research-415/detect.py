def scene_text_restore(msg):
 text=' '.join(msg.lower().split())
 text=re.sub(r'(?:says?|reads?|captioned|labelled|labeled)\s*[:=]?\s*["“][^"”]*["”]','',text)
 writing=r'(?:text|copy|manual|descriptions?|captions?|essays?|scripts?|notes?|instructions?|prose|articles?|documents?|booklets?|manuscripts?|writing|introductions?|drafts?|chapters?|stories|paragraphs?|headlines?|labels?|passages?|summaries|briefings?|catalogue)'
 if not re.search(r'\b'+writing+r'\b',text):return False
 if re.search(r'\b(?:no|without|omit|skip|never|disable|exclude|cannot|do not|don.t|not allowed to)\b[^.;!?]{0,44}\b(?:versions?|editions?|history|restor\w*|rollback|revert\w*)\b|\b(?:read[ -]only|view[ -]only|(?:viewing|preview|comparison|inspection|compare|browse) only|only (?:compare|view|browse|inspect)|without rolling back)\b',text):return False
 history=r'(?:editions?|versions?|revisions?|version history|revision history|prior drafts?|earlier drafts?)'
 for part in re.split(r'[.;!?]',text):
  if not re.search(r'\b'+history+r'\b',part):continue
  if re.search(r'\b(?:3d|cases?|software|plugins?|downloads?|releases?|limited editions?|mesh(?:es)?|camera|poses?|models?|orientation|materials?|assembly|geometry|cart|messages?|chat history|files?)\b',part) and not re.search(r'\b(?:editions?|versions?|revisions?) of (?:the |those |both |two |their |these |our |your |my |editable )*'+writing+r's?\b',part):continue
  if re.search(r'\b(?:restore|restored|restoring|recover|load (?:a |the )?(?:previous|earlier|older)|rollback|roll back|bring back|revert)\b',part) or re.search(r'\b(?:saved versions|version history|revision history)\b',part) and re.search(r'\b(?:edit|editable|writing|write|draft)\b',text):return True
 return False

