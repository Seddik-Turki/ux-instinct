from pilot import *
for mode in ('default',):
 with tempfile.TemporaryDirectory(prefix='workshop-') as td:
  p=Path(td)
  subprocess.run(['git','init','-q'],cwd=p,check=True)
  (p/'index.html').write_text('<title>Violet 628</title>')
  cmd=[shutil.which('codex'),'exec','--ephemeral','--skip-git-repo-check','-s','workspace-write','-C',td,'--ignore-user-config','-m','gpt-6.1-sol','-c','model_reasoning_effort="low"']
  if mode!='default':cmd+=['-c','windows.sandbox="'+mode+'"']
  r=subprocess.run(cmd+['--json','-'],cwd=p,input='Read index.html using Get-Content in this synthetic project once. Return the page title only or READ_FAILED. No other tools or files.',encoding='utf8',capture_output=True,errors='replace',timeout=130)
  events=[json.loads(s) for s in r.stdout.splitlines() if s.startswith('{')]
  items=[e['item'] for e in events if e['type']=='item.completed']
  success=any('Violet 628' in x.get('text','') for x in items)
  print(mode,success,r.returncode,[i.get('status') for i in items if i['type']=='command_execution'],[x for x in ['windows sandbox','refresh','access is denied','not supported','error','restricted','rejected','not allowed','blocked','denied','sandbox setup','createprocess','permission','policy','disabled','not found'] if x in r.stdout.lower()],flush=True)
  for x in items:
   if x.get('type')=='command_execution':
    print(list(x),re.sub(r'(?i)[a-z]:[^\n]*', '[path]',str(x.get('aggregated_output'))[:220]))
  if success or 'rejected' in r.stdout.lower() or 'policy' in r.stdout.lower():break

