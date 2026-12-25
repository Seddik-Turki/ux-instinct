from pathlib import Path
import re,gzip,hashlib,json
root=Path(__file__).resolve().parent
patterns={
 'zulip/zulip':r'(?i)(?:send|edit|move|delete|unsend|forward|quote|topic|draft|compose|retry|message).+\.mdx$',
 'mattermost/mattermost':r'(?i)(?:message|send|edit|reply|channel|draft|offline|network)',
 'ONLYOFFICE/web-apps':r'(?i)(?:track|comment|collab|version|review|recover|autosave|compare|restore|history)',
 'obsidianmd/obsidian-help':r'(?i)(?:recovery|history|conflict|recover|autosave|changes|sync.*issue|lost)',
 'microsoft/vscode-docs':r'(?i)(?:recover|autosave|hot.exit|conflict|backup|local.history|checkpoints|timelines?)',
 'KDE/documentation-docs-krita-org':r'(?i)(?:recover|autosave|backup|lost|crash|restor|history|sessions?)',
 'FreeCAD/FreeCAD-documentation':r'(?i)^wiki/(?:Std_.*(?:view|camera|select|zoom|focus|fit|pick)|.*(?:selection|navigation|orbit|camera|viewport)|view_(?:fit|zoom|front|top|right)).*\.md$',
 'playcanvas/developer-site':r'(?i)(?:orbit|camera-control|picking|multi.select|viewports?|selection)',
 'godotengine/godot-docs':r'(?i)(?:3d.*editor|viewports?|editor.*3d|3d.*navigation|gizmo|camera.*control|picking)'}
def read():
 hits=[]
 for family in ('manualtext','interactionhelp'):
  for file in sorted((root.parent.parent/'collection/raw'/family).glob('*.gz')):
   with gzip.open(file) as rows:
    for i,line in enumerate(rows):
     r=json.loads(line)
     repo=(r.get('repo') or r.get('repository') or '').removeprefix('https://github.com/')
     path=r.get('path') or r.get('source_path') or ''
     if repo not in patterns or not re.search(patterns[repo],path) or len(r.get('text',''))<250:continue
     if re.search(r'(?i)(?:translation|_template|_example|/po/|/locale/)',path):continue
     hits.append(dict(family=family,file=file.name,row=i,repo=repo,path=path,url=r['url'],digest=hashlib.sha256(line).hexdigest()))
 return hits
if __name__=='__main__':
 hits=read()
 hits.sort(key=lambda x:(x['repo'],x['path']))
 (root/'guide-index.local.json').write_text(json.dumps(hits,indent=2))
 from collections import Counter
 print(Counter(x['repo'] for x in hits))
 for i,x in enumerate(hits):
  if re.search(r'(?i)(forward|quote|delete.a.message|edit.a.message|trackchange|collaborat|compare|comment|review|versionhistory|recovery|conflict|session|camera|viewfit|boxselect|selectable|zoom|draft|resend|pick|viewport|unsend|selection|rotate)',x['path'].split('/')[-1]):print(i,x['path'].split('/')[-1][:65])
