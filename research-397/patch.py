from pathlib import Path
s=Path('../research-396/candidate/route.py').read_text(encoding='utf8')
a=s.index('def constrained_turn(')
b=s.index('def angular_edit(',a)
t=s[a:b].replace('film|not','film|clip of|not')
t=t.replace('  if not part or',r'''  if not part or''').replace(' chunks=re.split',r''' # Resolve contrast and a simultaneous camera action independently.
 text=re.sub(r'\bsun visor\b','visor',text)
 text=re.sub(r'\s+(?:but|while|whereas)\s+', '. ', text)
 chunks=re.split''')
t=t.replace('   if not re.search(direct,clause)',r'''   if re.search(r'\b(?:tilted|folded|swung|turned|rotated) (?:from|through|up to|by)\b',clause) and re.search(degrees,clause) and re.search(r'\b(?:using|via|with|by dragging)\b',clause):return True
   if re.search(r'\b(?:files?|folders?|thumbnails?|threads?|tabs?|links?|messages?|attachments?|chats?)\b',clause):continue
   if not re.search(direct,clause)''')
s=s[:a]+t+s[b:]
s=s.replace(' text=angular_context(text)\n # Camera',r''' # Text quoted as UI content does not instruct the viewer. Preserve
 # quoted product names and instructions outside the attributed string.
 text=re.sub(r'\b(?:saying|says|reads|reading|sentence|words|message|caption|label|example|text|phrase|comment|quote|title|copy)\s*[:=]?\s*(?:"[^"]*"|“[^”]*”|‘[^’]*’|\x27[^\x27]*\x27)', 'content',text)
 text=angular_context(text)
 # Camera''')
s=s.replace('recording of|caption instructs?', 'clip of|recording of|caption instructs?')
Path('candidate/route.py').write_text(s,encoding='utf8')

