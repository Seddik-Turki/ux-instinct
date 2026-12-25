from pathlib import Path
old=Path('../research-154/build.py').read_text()
code=old[:old.index("edits=[")].replace('research-148','research-154')+r"""
def patch(a,b):
 global src
 assert src.count(a)==1,(a,src.count(a))
 src=src.replace(a,b)
patch('read|view|show|display|scale|send|chat|see|browse','read|view|show|display|scale|send|chat|and message|see|browse')
patch('review text|description|entry text','review text|descriptions?|(?:wall|exhibit|museum) labels?|(?:campaign|project|creative|design|client) briefs?|(?:editorial|campaign|program|marketing|product|ad) copy|findings|runbooks?|playbooks?|entry text')
patch('edit(?:able|ing)?|revis(?:e|ing)|writ(?:e|ing)|update|rewrite) ', 'edit(?:able|ing|s)?|revis(?:e|es|ing)|writ(?:e|es|ing)|draft(?:s|ing)?|update|rewrite) ')
patch('(?:title|name|label|tags?|color|font|length|count|layout|style|metadata)', '(?:titles?|names?|labels?|tags?|colou?rs?|fonts?|length|count|layout|style|metadata)')
a=src.index("  if not ids and re.search(r'\\bchatting with")
b=src.index("  if not ids:return ''",a)
src=src[:a]+'''  if not set(ids)&{'chat','outbox'} and writing_with_chat(msg,['chat']):
   # Re-run the normal router for an explicit conversation with a recipient.
   normalized=re.sub(r'\\bchatting (?:with|in)\\b','chat with',msg,flags=re.I)
   normalized=re.sub(r'\\bmessage (?=(?:the|my|our|their|a|an) [\\w-]+\\b)','chat with ',normalized,flags=re.I)
   if normalized!=msg:
    other=plan(normalized)
    if set(other[0])&{'chat','outbox'}:ids,_,scene,detail=other

'''+src[b:]
"""+old[old.index("for n in ['package/route.py'"):].replace('2.17.29','2.17.30').replace('2.17.28','2.17.29')
Path('build.py').write_text(code)
p=Path('coverage.py')
p.write_text(p.read_text().replace('[148,154]','[154,156]'))


