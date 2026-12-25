"""Local differential fixture. Does not alter or count as a generated app."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import json,html
rows=[]
keys=['intro','script','chat']
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for groups in [[keys],[keys[:2],keys[2:]],[[k] for k in keys]]:
  for target in keys:
   for history in ['filled','empty']:
    for channel in ['keyboard','browser']:
     p=b.new_page(offline=True)
     src=''
     for i,fields in enumerate(groups):
      doc=''.join('<textarea id="'+k+'"></textarea>' for k in fields)
      src+='<iframe title="Editor '+str(i)+'" srcdoc="'+html.escape(doc,quote=True)+'"></iframe>'
     p.set_content(src)
     def field(k):return p.frame_locator('iframe').nth(next(i for i,g in enumerate(groups) if k in g)).locator('#'+k)
     def values():return [field(k).input_value() for k in keys]
     def action(rev):
      if channel=='keyboard':p.keyboard.press('Control+Shift+z' if rev else 'Control+z')
      else:field(target).evaluate("(e,command)=>e.ownerDocument.execCommand(command)",'redo' if rev else 'undo')
     for k in [target]+[x for x in keys if x!=target]:
      if k==target and history=='empty':continue
      field(k).focus();p.keyboard.insert_text(k)
     field(target).focus()
     before=values();action(False);undo=values();action(True);redo=values()
     row=dict(count=len(groups),target=target,history=history,channel=channel,before=before,undo=undo,redo=redo)
     row['ok']=undo==['' if k==target else k for k in keys] and redo==before
     rows.append(row);p.close()
 b.close()
Path('isolation.json').write_text(json.dumps(rows,indent=2))
for count in range(1,4):
 print(count,sum(x['ok'] for x in rows if x['count']==count),'of 12')
assert all(x['ok'] for x in rows if x['count']==3)
