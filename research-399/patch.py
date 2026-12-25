from pathlib import Path
s=Path('../research-398/fix/route.py').read_text(encoding='utf8')
needle=' cue=compose_guidance(msg,inline,script)\n'
assert s.count(needle)==1
s=s.replace(needle,needle+r''' # More than one body of prose can be visible next to a composer.
 # A shared native history can undo a sibling textarea instead of the focused one.
 if inline and 'these two only' in cue:
  bodies=set(re.findall(r'\b(?:intro(?:duction)?|script|body|summary|abstract|transcript|synopsis|description|caption|outline|article|notes?|headline|draft|report|chapter|blurb|lead|copy|brief|instructions|rationale|proposal|translation|commentary|text|manuscript)s?\b',msg.lower()))
  if (len(bodies)>1 and (len(re.findall(r"\beditable\b",msg,re.I))>=2 or re.search(r"\b(?:edit|editable|write) (?:[\w-]+ ){0,3}(?:intro(?:duction)?|summary|headline|abstract|outline|synopsis) and (?:the |an? |full )?(?:script|body|article|description|text|report|manuscript)\b",msg,re.I))) or re.search(r'\b(?:two|three|multiple|several|both|[2-9]) (?:editable )?(?:fields|editors|textareas|text areas|sections|passages)\b',msg,re.I):
   cue=cue.replace('For prose and chat, isolate native history for these two only.', 'Separate Undo for EVERY prose field and chat.').replace('Both get one titled srcdoc iframe each per project.', 'One titled srcdoc iframe per field per project. Never group textareas.').replace('Undo prose then chat, redo both via browser Undo and shortcuts separately.', 'Type in all. Refocus first. Undo only it. Redo. Test native and shortcut.').replace('If both are open, use one titled srcdoc iframe each.', 'Use one titled srcdoc iframe per field.').replace('Type in both. Undo prose then chat. Redo both.', 'Type in all. Undo first only. Redo it.')
''')
Path('candidate/route.py').write_text(s,encoding='utf8')


