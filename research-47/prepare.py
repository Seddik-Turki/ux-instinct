from pathlib import Path
import json
prev=Path('../research-46')
s=(prev/'build.py').read_text().replace('research-45','research-46').replace('2.13.5','2.13.6').replace('2.13.4','2.13.5').replace('996dfc25af336708a0b9fee74d6b94790ddc3337d840e83a5aeb141fc874033f','2cd86691024dec6672c3f08e5966803ff1a0efd31cc182f511cafbda2071e950')
s=s[:s.index(' start=')]+""" idx=route_text.index(' negative=r',route_text.index(' decision_input='))
 route_text=route_text[:idx]+route_text[idx:].replace('no|without|omit|exclude|disable|avoid|skip','no|without|omit|exclude|disable|avoid|skip|do not (?:include|add|show|offer|provide)|don.t (?:include|add|show|offer|provide)',1)
 route_text=route_text.replace(" if nontext and not prose:",(root/'scope.txt').read_text().rstrip())
"""+s[s.index(' path.write_text'):]
Path('build.py').write_text(s.replace('class InputAndReview','class EditorScopes'))
Path('matrix.py').write_text((prev/'matrix.py').read_text())
rows=json.loads((prev/'matrix-46.json').read_text())
Path('cases.json').write_text(json.dumps([[x['prompt'],x['review'],x['completion']] for x in rows],indent=2))

