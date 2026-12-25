from matrix import *
examples=[
(1,'Create a bakery production notebook. Each item has editable prep instructions and its own shift chat.'),
(1,'Build a team cookbook with recipe chat. Cooks can edit the name, servings, prep time, and method.'),
(1,'Build a dinner planning app with a group chat alongside editable recipes.'),
(1,'Create a classroom workspace. Teachers write assignment instructions while chatting with students.'),
(1,'Create a lab notebook with project chat. Researchers edit the experiment title, date, and procedure.'),
(1,'Build a writing room for editing a headline, an abstract and body copy. Add a live chat.'),
(1,'Build a travel journal. Edit the title, date and entry text. Chat with travel partners.'),
(1,'Build an app to compose memos alongside a team chat room.'),
(1,'Create a project board with chat. Teammates edit the summary, priority and acceptance criteria.'),
(1,'Build a workspace to write a tutorial with an editable introduction and detailed steps. Include team chat.'),
(0,'Build a store where people adjust the payment method and chat with support.'),
(0,'Build a recipe app with team chat. Let chefs rename dishes and change yield. Show cooking steps.'),
(0,'Build a group chat. People can edit the title and description of the group.'),
(0,'Build a trip dashboard where users edit the travel method and message the organizer.'),
(0,'Build a team workspace. Chat is switched off. Users edit the instruction text.'),
(0,'Build a recipe app with team chat. Users edit the recipe name but cannot edit the method.'),
(0,'Build a settings screen with an editable project name. Display its description. Include chat support.'),
(0,'Build an app with chat and cooking instructions that are locked. Edit the recipe image only.'),
(0,'Create a chat app with editable message text, attachments and mentions.'),
(0,'Create an issue tracker with live chat and a read-only ticket description. Allow editing the priority.')]
if __name__=='__main__':
 p=Path('validation-first.json')
 if p.exists():p=Path('validation-regression.json')
 rows=run(load(Path('release/package/route.py')),examples)
 p.write_text(json.dumps(rows,indent=2))
 print([i for i,r in enumerate(rows) if r['active']!=r['want']])

