from pilot import *
def generate(model,kind):
 folder=root/'host'
 folder.mkdir(exist_ok=True)
 dest=folder/(kind+'-'+model.split('-')[-1])
 if dest.with_suffix('.json').exists():return
 assert kind in ['project','portable','control','resume']
 inline=prompt.split('Read-only')[0]+'No external resources or dependencies. The entire current file follows. No additional source files are needed.\n'+(root/'fixture.html').read_text(encoding='utf8')
 guide=(root.parent/'research-60/map.txt').read_text(encoding='utf8')
 instruction="""# Interaction checks
When building or changing an interactive web page, use the guide below after the visual draft. Keep the existing visual design. Silently apply up to three relevant checks. If local commands are unavailable, reason through the expected behavior yourself. For this study only, report the selected topic IDs after your HTML block as a single line beginning with UXCHECKS. Report none when nothing applies.

"""+guide
 if kind=='resume':
  instruction+="""

For reentry into a writing task or non-sensitive form, remember the active field and selection range with its draft. On return, offer a contextual Continue action or restore the range on intentional keyboard entry into that field. Keep focus still on page load. Honor an explicit pointer placement. Clamp the range after changes. Clear it with the draft after successful completion. Check a caret in the middle of the second field."""
 dest.with_suffix('.attempt').touch(exist_ok=False)
 with tempfile.TemporaryDirectory(prefix='workshop-') as td:
  p=Path(td)
  subprocess.run(['git','init','-q'],cwd=p,check=True)
  shutil.copyfile(root/'fixture.html',p/'index.html')
  if kind in ('project','resume'):(p/'AGENTS.md').write_text(instruction,encoding='utf8')
  if kind=='portable':shutil.copytree(root/'candidate/ux-instinct',p/'.agents/skills/ux-instinct')
  cmd=[shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','read-only','-C',td,'--ignore-user-config','-m',model,'-c','model_reasoning_effort="low"','--json','-']
  r=subprocess.run(cmd,cwd=p,input=inline,encoding='utf8',capture_output=True,errors='replace',timeout=360)
 events=[json.loads(s) for s in r.stdout.splitlines() if s.startswith('{')]
 items=[e['item'] for e in events if e['type']=='item.completed']
 traces=[dict(skill='skill.md' in i.get('command','').lower(),route='route.py' in i.get('command',''),status=i.get('status')) for i in items if i['type']=='command_execution']
 answers=[it['text'] for it in items if it['type']=='agent_message']
 assert r.returncode==0 and answers
 text=answers[-1]
 block=re.search(chr(96)*3+r'(?:html)?\s*([\s\S]*?)'+chr(96)*3,text,re.I)
 raw=block[1] if block else text
 line=re.search(r'(?im)^UXCHECKS[ :\t-]*([a-z, \t-]*)',text)
 ids=line[1].strip() if line else None
 valid='<html' in raw.lower() or '<!doctype' in raw.lower()
 if valid:
  raw=raw[raw.lower().find('<!doctype'):] if '<!doctype' in raw.lower() else raw[raw.lower().find('<html'):]
  if '</html>' in raw.lower():raw=raw[:raw.lower().rfind('</html>')+7]
  dest.with_suffix('.html').write_text(raw.strip(),encoding='utf8')
 meta=dict(model=model,kind=kind,marker=ids,traces=traces,valid=valid,prompt=sha(inline.encode()),output=sha(dest.with_suffix('.html').read_bytes()) if valid else None,usage=[e['usage'] for e in events if e['type']=='turn.completed'])
 dest.with_suffix('.json').write_text(json.dumps(meta,indent=2))
 print(kind,model,valid,ids,traces,flush=True)
if __name__=='__main__':
 for m in ['gpt-6.1-sol','gpt-6.2-astra']:generate(m,'resume')
