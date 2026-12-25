   private=re.search(r"\b(?:no|without|disable|avoid|never|do not|don.t|must not|cannot|mustn.t|not)\s+(?:(?:allow|enable|use|support|any|ever|automatically)\s+){0,2}(?:(?:shared|synced|synchronized|cross[- ]tab)\s+drafts?|(?:share|sync|synchronize|sharing|syncing)\s+(?:the |my |their |our |message )?drafts?|draft\s+(?:sharing|sync(?:ing)?|synchronization))\b|\b(?:unshared|unsynced|per[- ]tab|tab[- ]local|isolated|separate)\s+(?:message )?drafts?\b|\bdrafts?\s+(?:(?:that|must|should|are|stay|remain|keep|be|is|always|only)\s+){0,4}(?:separate|isolated|independent per tab|per[- ]tab|tab[- ]local|not (?:shared|synced)|local to (?:each|one|the current) tab)\b",msg,re.I)
   # Privacy can describe audience even when a draft syncs between the author's tabs.
   limited=re.search(r'\b(?:private (?:message )?drafts?|drafts? (?:are |stay |remain )?private)\b',msg,re.I)
   sharing=re.search(r'\b(?:sync(?:ed|ing)?|share(?:d)?) (?:my |private |message )*drafts?\b|\bdrafts? [^.;!?]{0,32}\b(?:sync(?:ed|s)?|shared) (?:across|between)\b',msg,re.I)
   if not private and (not limited or sharing):
    extra=' Cancel Send if the room or draft revision changed between press and click. Keep the newer draft.'
    full=extra+' Require a matching pointer press for pointer clicks, even if the same words return. Never fall back to the latest draft. Allow keyboard activation separately.'
    if len(cue+full)<=LIMIT:cue+=full
    elif len(cue+extra)<=LIMIT:cue+=extra

