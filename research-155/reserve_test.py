from pathlib import Path
import json,subprocess,sys,hashlib
cases=[('1', 'Build an incident console where engineers edit playbooks and chat in a channel.'), ('2', 'Make a gallery manager. Staff revise object captions and message the curator.'), ('3', 'Create a grant workspace. Researchers draft project briefs and chat with reviewers.'), ('4', 'Build a field log. Inspectors write up observations and message their supervisor.'), ('5', 'Build a store admin. Sellers rewrite listing descriptions and chat with buyers.'), ('6', 'Build a campaign studio. Copywriters edit ad copy and chat with the client.'), ('7', 'Create a working group portal. Members write meeting minutes and chat in a team channel.'), ('8', 'Build a release desk. Editors revise release notes and chat with developers.'), ('9', 'Build a catalog screen. Edit description length limits and chat with sellers.'), ('10', 'Build a museum chat tool. Edit wall label colors and chat with staff.'), ('11', 'Build a tool to draft briefs without chat.'), ('12', 'Create an app for chatting with clients about runbooks. Users can edit only the workspace title.'), ('13', 'Build a messaging app. Let agents write a message about inspection findings.'), ('14', 'Create an operations site with a read-only runbook and editable chat messages.'), ('15', 'Create an admin job that updates runbooks and chat logs. No UI.'), ('16', 'Build a page to view meeting minutes and chat with participants.')]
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
 Path('reserve-'+version+'.json').write_text(json.dumps(dict(router=hashlib.sha256(path.read_bytes()).hexdigest(),rows=rows),indent=2))
 print(sum(x['active']==x['want'] for x in rows),len(rows))
