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

