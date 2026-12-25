from pathlib import Path as P
import json,tempfile,subprocess,shutil,hashlib
assert not P('author.json').exists()
assert all(hashlib.sha256(P(k).read_bytes()).hexdigest()==v for k,v in json.loads(P('frozen.json').read_text())['files'].items())
prompt="""Write eight original independent medium complexity web app benchmark briefs in English as a JSON array only. Each object has keys name (single unique short ASCII word), title (2-4 words), brief (two sentences starting with Build, 28 to 42 words), data (25 to 55 words of concrete synthetic sample records, IDs, business facts). The project domain must be different in every brief. First three are multi-conversation messaging apps with different product purposes. Include message history, replies, exchange of local attachments and multiple destinations naturally in business scope, with some longer histories and quotes in data. Next three are interactive 3D web apps with distinct purposes for inspecting and editing or annotating objects. Mention 3D directly. Specify simple procedural geometry feasible in vanilla HTML canvas, distinct objects and camera facts in data. Last two are unrelated non-messaging non-3D productivity apps. Avoid ticket dashboards, customer support, museums, rehearsals, order processing, publishing, retail, booking, subtitle editors, registration, upload archives, multilingual catalogs, scheduling, field monitoring, marina repair, logistics, forms-only tools. Each app must be feasible in a single HTML file with no network dependencies. All business data is local and fictional. Do not include any UX or style guidance, layout, keyboard controls, gestures, navigation behavior, test steps, hints, quality criteria, failure cases or technical instructions. No tools."""
with tempfile.TemporaryDirectory() as d:
 c=subprocess.run([shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','read-only','-C',d,'--ignore-user-config','-m','gpt-6.1-sol','-c','model_reasoning_effort="low"','--json','-'],cwd=d,input=prompt,encoding='utf8',capture_output=True,errors='replace',timeout=390)
 ev=[json.loads(l) for l in c.stdout.splitlines() if l.startswith('{')]
 replies=[e['item']['text'] for e in ev if e['type']=='item.completed' and e['item']['type']=='agent_message']
 if not replies:raise RuntimeError([e.get('message') for e in ev if e['type']=='error'][:1])
 s=replies[-1]
 data=json.loads(s[s.index('['):s.rindex(']')+1])
 P('author.json').write_text(json.dumps(dict(prompt=prompt,model='gpt-6.1-sol',data=data),indent=2,ensure_ascii=False),encoding='utf8')
 print(len(data))
