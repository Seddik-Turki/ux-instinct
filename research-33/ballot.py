from pathlib import Path
old=Path('../research-29')
s=(old/'review.py').read_text(encoding='utf8')
s=s[:s.index('tasks=')]+"""tasks={
 'soundcheck':('Soundcheck','Go offline. Send “Early cue” in Strings and start an unsent note in Crew. Reconnect twice. Check both rooms. Try a reply and switch rooms before sending.'),
 'errata':('Errata','Accept the second blue glass replacement and immediately undo, then redo. Restart. Add a few words to the start of the translation, wait two seconds and try accepting again. Check both occurrences and the remaining proposal.'),
 'roster':('Roster','Start applications for two productions. Give each a distinct note. Save, change productions and return. Try submitting an incomplete application. Check what survives.'),
 'escapement':('Escapement','Explode the timer, choose the red hammer and orbit. Hide it. Pick another visible part and collapse the timer. Try the fullscreen action and F while the scene has focus.')}
"""+s[s.index('def readapp'):]
s=s.replace('for modelrun in [0,1]:','for modelrun in [1]:').replace("name=='axis'","name in ('soundcheck','errata')").replace("label=label+' · '+str(modelrun+1)","label=label")
Path('review.py').write_text(s,encoding='utf8')
s=(old/'review.template.html').read_text(encoding='utf8').replace('Round 29','Round 33').replace('round29','round33').replace('ux-instinct-29','ux-instinct-33')
Path('review.template.html').write_text(s,encoding='utf8')
Path('verify.py').write_bytes((old/'validate.py').read_bytes())
s=(old/'inspect_archive.py').read_text().replace("app=='axis'","app in ('soundcheck','errata')").replace("for model in ['astra','sol']:","for model in ['astra' if dmodel=='sol' else 'sol']:").replace(" assert pilot.sha(df", " if not df.exists():continue\n assert pilot.sha(df")
Path('audit.py').write_text(s)
