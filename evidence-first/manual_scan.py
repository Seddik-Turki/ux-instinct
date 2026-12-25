from pathlib import Path
import gzip,json,re
matches=[]
for key in ['productguides','manualtext','componentguides']:
 for p in sorted((Path(__file__).resolve().parent.parent/'collection/raw'/key).glob('*.gz')):
  for i,line in enumerate(gzip.open(p)):
   a=json.loads(line)
   path=a.get('path') or a.get('source_path')
   if a['repo'] not in ('zulip/zulip','godotengine/godot-docs','alphagov/govuk-design-system','nhsuk/nhsuk-service-manual','shopify/polaris','microsoft/vscode-docs','FreeCAD/FreeCAD-documentation'): continue
   if re.search(r'(read-receipts|read-messages|mark.*read|unread|muting|drafts|message-links|message-link|navigation.*3d|3d.*navigation|3d.*editor|^.*mouse_navigation|error.summary|error.message|question.pages|cookie.banner|bulk.action|index.table|timeline|local.history|gender|check.answers|notification.settings)',path,re.I) and not re.search(r'\.(?:[a-z][a-z])(?:-|\.)|/images/|/examples/|/test/',path):
    matches.append([key,p.name,i,path])
print(len(matches),"manual candidates")
Path(__file__).resolve().with_name('manuals.local.json').write_text(json.dumps(matches))
