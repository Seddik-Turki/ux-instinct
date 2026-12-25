from pathlib import Path
f=Path('build.py')
s=f.read_text()
s=s[:s.index(" a='notebook'")]+""" a='def local_prose_target(text):'
 s=s.replace(a,Path('patch.txt').read_text(encoding='utf8')+'\\n'+a)
 s=s.replace(' # An offline toggle does not ask for workspace switching.', ' text=editorial_action(text)\\n # An offline toggle does not ask for workspace switching.')
 s=s.replace(' # Tutorial content inside an editor', ' text=editorial_action(text)\\n # Tutorial content inside an editor')
 s=s.replace('def field_guidance(msg,ids,stage):','def field_guidance(msg,ids,stage):\\n msg=editorial_action(msg.lower())')
 s=s.replace('and local_prose_target(text):','and (local_prose_target(text) or has(r"articles?",text)):')
""" +s[s.index(' data[k]=s.encode()'):]
s=s.replace(".replace('Queue before await.', 'Queue before await.')\n",'\n').replace('""".replace(".replace(\'Queue before await.\', \'Queue before await.\')","")+a)','"""+a)')
f.write_text(s)

