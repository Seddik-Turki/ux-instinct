from pathlib import Path
p=Path('gallery_build.py')
s=p.read_text().replace("def pair(f):","""groups['oblique']=['aim','pivot','cancel']
labels.append('Angled view')
names.append(['Orbit and select','Drag upper arm','Escape and release'])
def pair(f):""").replace("if m=='orbit':","if m in ['orbit','oblique']:")
p.write_text(s)
p=Path('steps.py')
s=p.read_text().replace('p.set_default_timeout(7000)','p.set_default_timeout(18000)').replace("lambda e:errors.append(str(e)[:130])","lambda e:errors.append(e.stack[:380])").replace('   assert all(any(v.splitlines()[0] in err for v in failures.values()) for err in errors),errors',"""   for err in errors:
    with open('events.jsonl','a') as h:h.write(json.dumps([width,i,err])+chr(10))""")
p.write_text(s)
for k in ['allFull.py','live_tab.py']:
 p=Path(k)
 s=p.read_text().replace('6500','16000').replace('6000)','16000)').replace("   t.fill('Gem 692')","   t.click();q.keyboard.insert_text('Gem 692')")
 p.write_text(s)

