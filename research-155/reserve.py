from pathlib import Path
p=Path('transfer.py')
s=p.read_text()
a=s.index('cases=[')
b=s.index('if __name__')
hold=[
'Build an incident console where engineers edit playbooks and chat in a channel.',
'Make a gallery manager. Staff revise object captions and message the curator.',
'Create a grant workspace. Researchers draft project briefs and chat with reviewers.',
'Build a field log. Inspectors write up observations and message their supervisor.',
'Build a store admin. Sellers rewrite listing descriptions and chat with buyers.',
'Build a campaign studio. Copywriters edit ad copy and chat with the client.',
'Create a working group portal. Members write meeting minutes and chat in a team channel.',
'Build a release desk. Editors revise release notes and chat with developers.',
'Build a catalog screen. Edit description length limits and chat with sellers.',
'Build a museum chat tool. Edit wall label colors and chat with staff.',
'Build a tool to draft briefs without chat.',
'Create an app for chatting with clients about runbooks. Users can edit only the workspace title.',
'Build a messaging app. Let agents write a message about inspection findings.',
'Create an operations site with a read-only runbook and editable chat messages.',
'Create an admin job that updates runbooks and chat logs. No UI.',
'Build a page to view meeting minutes and chat with participants.']
Path('reserve_test.py').write_text(s[:a]+'cases='+repr([(str(i+1),q) for i,q in enumerate(hold)])+'\n'+s[b:].replace('transfer-','reserve-'))

