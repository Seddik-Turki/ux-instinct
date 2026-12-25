"""Exploratory comparison with a pointer in place of the embedded guidance."""
import tempfile,json,re
from pathlib import Path
import trial
from playwright.sync_api import sync_playwright
root=trial.A/'router'
root.mkdir(exist_ok=True)
policy="""When implementing or reviewing user interactions in a web UI (including dashboards, media viewers and editors), consult the project skill at .agents/skills/build-web-interactions/SKILL.md before implementing. Keep other design guidance. Skip for static pages, styling alone or unrelated work."""
for task in ['viewer','editor','landing']:
 out=root/(task+'.json')
 if out.exists():continue
 with tempfile.TemporaryDirectory(dir='.') as tmp:
  d=Path(tmp).resolve()
  trial.prep(d,'skill')
  (d/'AGENTS.md').write_text(policy,encoding='utf8')
  msg=trial.prompt(task,'both')
  text,info=trial.call(d,msg)
  m=re.search(r'\x60{3}(?:javascript|js)?\s*([\s\S]*?)\x60{3}',text,re.I)
  js=m[1] if m else text
  (root/(task+'.js')).write_text(js,encoding='utf8')
  info.update(prompt=trial.run.digest(msg.encode()),policy=policy)
 with sync_playwright() as p:
  b=p.chromium.launch(channel='chrome')
  info['result']=trial.run.transfer.grade(b,task,js);b.close()
 out.write_text(json.dumps(info,indent=2))
 print(task,info['reads'],info['result']['pairs'],flush=True)
