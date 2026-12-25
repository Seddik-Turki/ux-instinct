from pathlib import Path
p=Path('structured.txt')
s=p.read_text().replace('review text|description|notes?',r'review text|description|entry text|procedure|introduction|acceptance criteria').replace('profile|bio','profile|bio|of (?:the |a )?(?:group|channel|room)').replace(' if has(r\'recipes?',""" if has(r'notebook|journal|lab|project|class|workspace|board',text):fields+=r'|notes?'
 if has(r'recipes?""")
p.write_text(s)
p=Path('build.py')
s=p.read_text().replace('metadata|headline','metadata|headline|image|photo|icon').replace('Save only changed fields and keep drafts through recalculation.', 'Keep drafts through recalculation.').replace('Use the existing prose field.',"Use the existing prose field.").replace("  cue+='Use the existing prose field.", """  cue=cue.replace('Edit notes, type a message, then undo notes first. Verify chat and focus stay put. ','').replace('Test browser Undo and Ctrl/Cmd+Z with Shift redo. ','')
  cue+='Use the existing prose field. Type there, then in chat.""").replace('with both browser commands and shortcuts.', 'separately via browser commands and Ctrl/Cmd+Z with Shift redo. Check focus and both values each time.').replace('for n in [\'package/route.py\'',r'''src=src.replace("has(r'shared scratchpad',msg.lower())","has(r'shared scratchpad|compose memos?',msg.lower())")
# Avoid mistaking an editor brief for a request to produce the underlying prose.
pos=src.index(" if has(r'(?:write|draft|update|create|generate|edit|add)")
src=src[:pos]+r""" editor_ui=has(r'(?:build|create|make) (?:an? |the )?(?:project board|workspace|app|editor)',text) and has(r'(?:team |live )?chat',text) and prose_list(text)
"""+src[pos:].replace(" if has("," if not editor_ui and has(",1)
src=src.replace('walkthrough|tutorial|read.only',r'walkthrough|tutorial(?! with an? editable)|read.only')
for n in ['package/route.py' ''')
p.write_text(s)
