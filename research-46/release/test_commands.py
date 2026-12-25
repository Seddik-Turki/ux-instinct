from pathlib import Path
import unittest,sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'package'))
import route
class GuideCases(unittest.TestCase):
 def test_command(self):
  for q,keys,advice in [
   ('Build a team messenger with message scheduling',{'dispatch','outcome'},'delivery races'),
   ('Build a chat with message search',{'chat','findmessage','search'},'private query'),
   ('Add file recovery to an editor',{'snapshots','reentry'},'snapshot contains'),
   ('Build a 3D assembly viewer with a linked scene tree',{'media','selectiontree','picking'},'stable object IDs'),
   ('Add box zoom to the WebGL viewer',{'framing'},'pivot')]:
   with self.subTest(q=q):
    ids,body=route.select(q)
    self.assertTrue(keys<=set(ids),ids)
    self.assertIn(advice,body)
    self.assertNotIn(advice,route.deferred(q))
    self.assertLessEqual(len(body),1450)
 def test_scope(self):
  for q,avoid in [
   ('Make a camera control panel for a webcam',{'manipulation'}),
   ('Build an editor for picking a color in 3D',{'picking'}),
   ('Add message search to the email inbox',{'findmessage','chat'}),
   ('Build a dashboard for virtual machine snapshot history',{'snapshots'}),
   ('Create a messaging tool without scheduled messages or message search',{'dispatch','findmessage'}),
   ('Create an assembly viewer without a scene tree',{'selectiontree','picking'}),
   ('Explain camera controls in a CAD viewer',{'manipulation','media'})]:
   self.assertFalse(set(route.select(q)[0])&avoid,q)



class VisiblePart(unittest.TestCase):
 def test_compound(self):
  q='Build a 3D assembly viewer with a scene tree, entity picking, camera controls and Fit All.'
  ids,body=route.select(q)
  self.assertEqual(set(ids),{'selectiontree','framing','picking','media'})
  for phrase in ('geometry itself','lost capture','orbit','fullscreen'):
   self.assertIn(phrase,body)
   self.assertNotIn(phrase,route.deferred(q))
  self.assertLessEqual(len(body),1450)

class OlderTab(unittest.TestCase):
 def test_saves(self):
  for q in ['Build an editor that saves as you type','Create an offline notebook with background sync','Fix the writing app that loses my last words','Build a document editor with automatic saving']:
   self.assertIn('edits',route.select(q)[0],q)
  for q in ['Build a document editor without autosave','Explain automatic saving in an editor','Build a background sync monitor','Create a static page about delayed saves']:
   self.assertNotIn('edits',route.select(q)[0],q)
 def test_stale(self):
  q='Build a team chat with message search and scheduled messages'
  ids,body=route.select(q)
  self.assertIn('revive canceled',body)
  self.assertIn('findmessage',ids)
  self.assertLessEqual(len(body),1450)

class Overlap(unittest.TestCase):
 def test_shared(self):
  for q in ['Build an editor with autosave','Build a messenger with scheduled messages and message search','Create a writing app with file recovery from snapshots and sync history']:
   ids,body=route.select(q)
   self.assertIn('shared lock',body)
   self.assertLessEqual(len(body),1450)
   self.assertNotIn('shared lock',route.deferred(q))
 def test_visible(self):
  ids,body=route.select('Build a 3D viewer with a scene tree and Fit All.')
  self.assertIn('silhouette',body)

class QuietAfterEdit(unittest.TestCase):
 def test_quiet(self):
  for q in ['Build a team document editor with version history','Create an editor with file recovery from snapshots and sync history','Build a notebook that saves as you type']:
   ids,body=route.select(q)
   self.assertIn('zero idle writes',body)
   self.assertLessEqual(len(body),1450)

class CopyLabels(unittest.TestCase):
 def test_duplicate(self):
  q='Build a notebook editor with file recovery from snapshots and sync history'
  ids,body=route.select(q)
  for phrase in ('identical titles and timestamps','zero idle writes','Reopen both by ID'):
   self.assertIn(phrase,body)
   self.assertNotIn(phrase,route.deferred(q))
  self.assertLessEqual(len(body),1450)

class ReturnAfterSend(unittest.TestCase):
 def test_origin(self):
  for prompt in ['Build a team messenger with scheduled messages and message search','Create a chat with offline sending and attachments']:
   ids,body=route.select(prompt)
   self.assertIn('original room',body)
   self.assertIn('draft revision',body)
   self.assertLessEqual(len(body),1450)
 def test_contrast(self):
  ids,body=route.select('Build a 3D scene viewer with scene tree, picking and Fit All')
  self.assertIn('contrasting outline',body)
  self.assertNotIn('contrasting outline',route.select('Build a chat with a tree of replies')[1])

class QueueAndHistory(unittest.TestCase):
 def test_outbox(self):
  for key,examples in {'outbox': ['Build a team messenger with an outbox.', 'Create a chat for volunteer groups with replies, a composer and an outbox.', 'Add an online/offline switch to a direct messaging app.', 'Build a messenger with a network toggle for going offline.', 'Build a conversation app where sent posts wait for a connection.', 'Add an outbox to the chat composer.', 'Make a group chat with offline sending.', 'Build an onboard crew chat with a list of unsent messages.', 'Make a chat with an offline mode', 'Support a local outbox for direct messages'], 'avoid': ['Build a chat without an outbox.', 'Build a messaging app without an online/offline switch.', 'Create an email inbox with an outbox.', 'Explain how to use an outbox in chat.', 'Build a staff status dashboard with an online/offline switch.', 'Implement the transactional outbox pattern in a server.', 'Build a chat with a presence indicator showing who is offline.', 'Build a messenger with an offline users list.', 'Write unit tests for a messaging outbox.', 'Implement the offline documentation of a chat tool.', 'Build a message broker dashboard with a transactional outbox.', 'Create an outbox icon for a chat theme. Styling only.', 'Add a chat outbox icon', 'Build a chat with no connection indicator', 'Build an email client with a message outbox', 'Create a chat app without an outbox or offline sending', 'Make a chat with no local outbox and no offline mode']}.items():
   for q in examples:
    with self.subTest(q=q):
     ids,checks=route.select(q)
     self.assertEqual('outbox' in ids,key=='outbox')
     self.assertLessEqual(len(checks),1450)
     if key=='outbox':
      self.assertIn('stale tab',checks)
      self.assertIn('chat',ids)
      self.assertNotIn('stale tab',route.deferred(q))
 def test_review_order(self):
  ids,checks=route.select('Build an editor with inline suggestions, accept and reject actions, and autosave.')
  for part in ('Ctrl/Cmd+Z','undo typing, undo review','proposal status'):
   self.assertIn(part,checks)
 def test_preferences(self):
  ids,checks=route.select('Build a compact group chat with replies and an outbox.')
  for part in ('configured keys','reply ID','operation ID','reload support'):
   self.assertIn(part,checks)

class DecisionFocus(unittest.TestCase):
 def test_small_parts(self):
  ids,body=route.select('Build a 3D exploded view of a mechanical assembly with a parts tree and fullscreen.')
  for s in ('small parts','precise list selection','pivot','fullscreenchange'):
   self.assertIn(s,body)
  self.assertLessEqual(len(body),1450)
 def test_focus_before_followup(self):
  ids,body=route.select('Build a document editor with inline suggestions, accept and reject, and autosave.')
  for s in ('Return focus','immediately after accept or reject','contextual touch undo','undo typing, undo review'):
   self.assertIn(s,body)
  self.assertLessEqual(len(body),1450)

class SavedProposal(unittest.TestCase):
 def test_resolution(self):
  ids,body=route.select('Build a document editor with inline suggestions, accept and reject, and autosave.')
  self.assertIn('After autosave resolve by document and proposal ID',body)
  self.assertIn('proposal status',body)
  self.assertLessEqual(len(body),1450)

class Mask(unittest.TestCase):
 def test_dense_scene(self):
  ids,body=route.select('Build a 3D exploded assembly viewer with a parts tree, fullscreen and orbit controls.')
  for signal in ('integer scanline IDs','unblended IDs','silhouette','fullscreenchange','pivot'):
   self.assertIn(signal,body)
  self.assertLessEqual(len(body),1450)

class Density(unittest.TestCase):
 def test_high_density(self):
  ids,body=route.select('Build a 3D exploded assembly viewer with a parts tree, fullscreen and orbit controls.')
  for signal in ('integer scanline IDs','unblended IDs','silhouette','fullscreenchange','pivot','display DPR','mask scale'):
   self.assertIn(signal,body)
  self.assertLessEqual(len(body),1450)

class Preservation(unittest.TestCase):
 def test_binding(self):
  ids,t=route.select("Build a production messenger with channels, message replies, an outbox and a compact rundown.")
  for signal in ('configured keys','at every width','original room','reply ID','229','operation ID','draft revision'):
   self.assertIn(signal,t)
  self.assertLessEqual(len(t),1450)
 def test_competing(self):
  ids,t=route.select("Build an editing desk for three cookbook recipes with editable method text, reviewer suggestions with accept and reject, and autosave.")
  for signal in ('base revision','conflict copy','two tabs','zero idle writes','proposal status','older acknowledgement','independent history'):
   self.assertIn(signal,t)
  self.assertLessEqual(len(t),1450)

class LanguageCoverage(unittest.TestCase):
 def test_alternate_phrasing(self):
  for expected,q in [['chat', 'Build a private channel for night-shift staff to talk to each other.'], ['chat', 'Create a two-person DM window inside a project tracker.'], ['chat', 'Make a threaded inbox where moderators can reply to residents.'], ['chat', 'Build a conversation pane with a composer and a send icon.'], ['outbox', 'Build a messenger for field teams with scheduled sync and offline sending.'], ['edits', 'Make a writing workspace that keeps unfinished changes between visits.'], ['edits', 'Build a recipe notebook that saves while I type.'], ['edits', 'Create a project brief editor with autosave.'], ['reviewedits', 'Build a manuscript editor with tracked changes and a reviewer sidebar.'], ['reviewedits', 'Create a draft workspace where a publisher accepts or rejects suggested wording.'], ['picking', 'Build an interactive 3D gearbox cutaway with clickable components.'], ['picking', 'Make a WebGL viewer where I can tap individual meshes.'], ['selectiontree', 'Build a 3D product viewer with a scene hierarchy and hide toggles.'], ['selectiontree', 'Create a 3D assembly viewer with a parts tree and orbit controls.'], ['framing', 'Build a WebGL scene inspector with a frame selected action.'], ['framing', 'Create a 3D model viewer with a fit-to-view button.'], ['!chat', 'Create a static ad for a messenger showing a conversation.'], ['!chat', 'Fix a message broker retry test in the backend.'], ['!outbox', 'Build an admin chart for a transactional outbox service.'], ['!edits', 'Write a guide to document autosave and draft recovery.'], ['!reviewedits', 'Make an acceptance dashboard for approved and rejected returns.'], ['!picking', 'Design a landing page for a 3D studio using still photographs.'], ['!selectiontree', 'Create a flat parts inventory table for a workshop.'], ['!framing', 'Build a video editing tool with a frame selection counter.']]:
   ids,t=route.select(q)
   self.assertEqual(expected.lstrip('!') in ids,not expected.startswith('!'),q)
   self.assertLessEqual(len(t),1450)

class Recoverability(unittest.TestCase):
 def test_reopen(self):
  ids,body=route.select('Build a writing workspace that saves while I type.')
  for part in ('shared lock','conflict copy','Reopen both via UI','Test startup and success'):self.assertIn(part,body)
 def test_staff(self):
  self.assertIn('chat',route.select('Create a staff DM window for event organizers')[0])
  self.assertNotIn('edits',route.select('Build a report on how often the editor saves notes while I type.')[0])

class ProposalRouting(unittest.TestCase):
 def test_proposals(self):
  for q,review,completion in [['Build an annotated essay editor with proposed revisions, accept and reject, and autosave.', True, False], ['Create a music magazine copy editor with proposed changes and accept or reject decisions.', True, False], ['Build a journal tool where authors approve or reject suggested edits to an abstract.', True, False], ['Add inline prose revisions to a writing app. The editor can accept or reject a proposed change.', True, False], ['Create a book editor with proposed wording, accept and reject, plus author name autocomplete.', True, True], ['Build an invoice dashboard for approving and rejecting proposed budget changes.', False, False], ['Make a publishing dashboard for accepting and rejecting submissions.', False, False], ['Create a playlist of suggested tracks with accept and reject buttons.', False, False], ['Build a search field for essay titles with autocomplete suggestions.', False, True], ['Build a record store search box with typeahead suggestions.', False, True], ['Create an essay editor without proposed revisions. Include a combobox for author suggestions.', False, True], ['Build a team editor without proposed changes or review actions.', False, False], ['Build a document editor that suggests recipient addresses in the sharing window.', False, None], ['Build a print-only report of proposed changes to the inventory budget.', False, False]]:
   ids,t=route.select(q)
   self.assertEqual('reviewedits' in ids,review,q)
   if completion is not None:self.assertEqual('suggestions' in ids,completion,q)
   self.assertLessEqual(len(t),1450)

class BoundaryRouting(unittest.TestCase):
 def test_proposals(self):
  for q,review,completion in [['Create an essay editor with a byline search field and autocomplete.', False, True], ['Build a legal drafting editor for approving or rejecting proposed revisions from counsel.', True, False], ['Add accept and reject actions for proposed corrections in a textbook editor.', True, False], ['Build an editor for a community magazine where staff reject proposed changes to a feature story.', True, False], ['Make a manuscript workspace with proposed edits. Authors can accept each one.', True, False], ['Create a draft article editor. Provide an author combobox as well as proposed corrections to accept or reject.', True, True], ['Build an editor for a product price list. Finance can accept or reject proposed changes to prices.', False, False], ['Build a poetry editor without proposed edits. Show poem titles in an autocomplete.', False, True], ['Create an editor for suggested playlist changes with accept and reject.', False, False], ['Build a reading app with book suggestions and a score for each recommendation.', False, False], ['Write an essay about editing strategies for accepting or rejecting proposed changes.', False, False], ['Make a manuscript editor with reviewer suggestions but no autocomplete field.', True, False], ['Build a code editor with typeahead for variable names.', False, True], ['Create a document editor with an address autocomplete for sharing and reviewer suggestions to accept or reject.', True, True], ['Build an editor for proposals about city park budgets. Approve or reject each proposal.', False, False], ['Build a 3D level editor with suggested changes to object placement, then accept or reject the layout.', False, False]]:
   ids,t=route.select(q)
   self.assertEqual('reviewedits' in ids,review,q)
   if completion is not None:self.assertEqual('suggestions' in ids,completion,q)
   self.assertLessEqual(len(t),1450)

class InputAndReview(unittest.TestCase):
 def test_proposals(self):
  for q,review,completion in [['Build a contract editor. The reviewer can approve proposed edits or reject them.', True, False], ['Make a collaborative article editor that lets writers accept or reject proposed wording.', True, False], ['Build a chapter workspace with tracked revisions and accept/reject controls.', True, False], ['Create a bilingual editing desk that reviews proposed corrections before publication. The translator accepts one change at a time.', True, False], ['Create a screenplay editor where the author rejects individual proposed changes.', True, False], ['Build a proofreading interface with an essay, suggested edits, accept and reject.', True, False], ['Build a scientific writing app that presents tracked edits and an author-picker combobox. Researchers may reject edits.', True, True], ['Build an essay editor with an inline suggestion mode and an autocomplete for references.', True, True], ['Create a literature search page with typeahead for journal names.', False, True], ['Add title autocomplete to an article editor. Keep the article text read only.', False, True], ['Build a writing app without reviewer suggestions, with tag autocomplete.', False, True], ['Create an editor for mailing labels with address suggestions.', False, True], ['Make a document search box with suggested queries as the user types.', False, True], ['Build a shopping list with a combobox for grocery names.', False, True], ['Build a board to approve proposed changes to staff schedules.', False, False], ['Build a map editor where dispatchers accept proposed changes to the route.', False, False], ['Build a 3D furniture layout editor where the customer accepts or rejects suggested changes to placement.', False, False], ['Build a video editor with suggested cuts, an accept button and a timeline.', False, False], ['Build a feed of suggested books to rate, save or dismiss.', False, False], ['Write a short essay about how proofreading works.', False, False], ['Create an email to a reviewer asking them to approve proposed edits.', False, False], ['Add a static mockup of a combobox to a magazine cover.', False, False], ['Make an app to read essays with no reviewer suggestions or autocomplete.', False, False], ['Change only the color of the accept button in a manuscript editor with reviewer suggestions.', False, False]]:
   ids,t=route.select(q)
   self.assertEqual('reviewedits' in ids,review,q)
   if completion is not None:self.assertEqual('suggestions' in ids,completion,q)
   self.assertLessEqual(len(t),1450)
