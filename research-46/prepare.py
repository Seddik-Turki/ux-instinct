from pathlib import Path
import json
old=Path('../research-45')
s=(old/'build.py').read_text().replace("research-44","research-45").replace("2.13.4","2.13.5").replace("2.13.3","2.13.4").replace('306384f4fcad7579eba88ff7e72d4b41d6dbbad263b80262a1f186c6aa7a9bef','996dfc25af336708a0b9fee74d6b94790ddc3337d840e83a5aeb141fc874033f')
s=s[:s.index(' more=')]+""" start=route_text.index(' other_editor=')
 end=route_text.index(" if has(r'(?:edit|change|remove|delete|correct) (?:a |the )?message",start)
 route_text=route_text[:start]+(root/'scope.txt').read_text(encoding='utf8')+route_text[end:]
 route_text=route_text.replace('authors?|editors?|reviewers?|users?', 'authors?|editors?|reviewers?|users?|(?:the )?translator')
 route_text=route_text.replace("PROSE+r'|editor|documents?|legal drafting'","PROSE+r'|editor|documents?|legal drafting|bilingual|translation|translator'")
 route_text=route_text.replace("and not has(r'autocomplete|typeahead|combobox|(?:search|query|address|recipient|mention) suggestions?',text):","and not completion:")
"""+s[s.index(' path.write_text'):]
Path('build.py').write_text(s.replace('class BoundaryRouting','class InputAndReview'))
Path('cases.json').write_bytes((old/'fresh.json').read_bytes())
