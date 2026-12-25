from pathlib import Path
import json,subprocess,sys,hashlib
cases=[
 ('Exhibit labels','Build an exhibit planner. Curators rewrite wall labels and chat with installers about each exhibit.'),
 ('Inspection reports','Build an inspection desk where technicians edit their findings and message the dispatcher.'),
 ('Program copy','Create a festival planner. Organizers draft program copy and chat with the venue team.'),
 ('Shift handoff','Build a shift handover board. Each shift has a handover note you can revise and a group chat.'),
 ('Campaign brief','Build a brand studio for writing campaign briefs and chatting with clients.'),
 ('Product copy','Create a catalog desk. Merchants edit product descriptions and chat with suppliers about each item.'),
 ('Runbook','Build an operations workspace. The team edits a runbook while chatting in a channel.'),
 ('Episode script','Build a radio producer workspace. Hosts revise the script and chat with the sound engineer.'),
 ('Archived chat','Build a radio producer workspace. Hosts revise the script and read an archived chat transcript.'),
 ('Chat alone','Create a team messaging app. Let people edit their own sent messages and rename channels.'),
 ('Read only','Create a catalog desk. Merchants read product descriptions and chat with suppliers about each item.'),
 ('Numbers','Build a festival planner. Organizers edit ticket prices and chat with the venue team.'),
 ('Documentation','Write an article on how to edit documents while chatting.'),
 ('Backend','Implement a backend job that indexes project notes and chat messages. No UI.'),
 ('Comments','Build an exhibit planner. Curators rewrite wall labels and view a read-only feedback feed.'),
 ('Metadata','Create a team chat app. Let people edit the channel icon and topic color.')]
if __name__=='__main__':
 version=sys.argv[1] if len(sys.argv)>1 else '154'
 path=Path('../research-'+version+'/release/package/route.py')
 rows=[]
 for i,(title,q) in enumerate(cases):
  for standalone in [False,True]:
   prompt=q+(' Return a standalone HTML file.' if standalone else '')
   result=subprocess.check_output([sys.executable,str(path),'hook-inline'],input=json.dumps({'prompt':prompt}),encoding='utf8')
   h=json.loads(result or '{}').get('hookSpecificOutput',{}).get('additionalContext','')
   active='focused field' in h and 'sent message' in h
   rows.append(dict(title=title,prompt=prompt,want=i<8,standalone=standalone,active=active,focus='without clicking' in h,hint=h))
   if active!=(i<8):print(title,standalone,active,len(h))
 Path('transfer-'+version+'.json').write_text(json.dumps(dict(router=hashlib.sha256(path.read_bytes()).hexdigest(),rows=rows),indent=2))
 print(sum(x['active']==x['want'] for x in rows),len(rows))
