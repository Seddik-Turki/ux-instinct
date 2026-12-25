from pathlib import Path
import json,zipfile,sys,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent
prev=root.parent/'research-29'
release=root/'release'
archive=prev/'UX-Instinct-v2.10.6.zip'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(archive.read_bytes())=='a967da78b49251d54289208aea0b4c24c049dc5cc4d15823aa0fc99091954d4e'
with zipfile.ZipFile(archive) as z:
 names=z.namelist()
 z.extractall(release)
a=json.loads((release/'package/library.json').read_text(encoding='utf8'))
route=(release/'package/route.py').read_text(encoding='utf8')
needle="  if requested(r'no (?:signal|connection|service)"
assert route.count(needle)==1
route=route.replace(needle,r"""  # An outbox in a conversation may be named separately from the app.
  if has(r'chats?|chatrooms?|messaging|messengers?|conversations?|team channels?|direct messages?|group dms?|message composer',text) and not has(r'transactional outbox|email outbox|outbox pattern|outbox table|outbox worker|outbox relay',text):
   if requested(r'outbox(?! (?:icons?|logos?|copy|illustrations?|schema|metrics))|offline sending|unsent messages?|(?:online ?[/\-] ?offline|offline ?[/\-] ?online) (?:switch|toggle|mode)|(?:network|connection) (?:switch|toggle) for going offline|(?:sent |outgoing )?(?:posts?|messages?) wait for (?:a |the )?(?:connection|network|reconnect)'):
    include('outbox')
"""+needle)
# Strip excluded outbox features for matching only. Keep other chat actions intact.
route=route.replace('def contextual(text,scene,include):',r"""def delivery_scope(text):
 if has(r'e-?mail (?:client|inbox|outbox|application|app)|mail client|transactional outbox|outbox worker|outbox schema',text) and not has(r'chat|messenger|direct messages?',text):
  return ''
 feature=r'(?:(?:an?|the|any) )?(?:(?:chat|message|local|shared) )?(?:outbox|offline (?:sending|mode|chat|messages?)|online ?/ ?offline (?:switch|toggle))'
 text=re.sub(r'\b(?:without|no|omit|exclude|skip|disable|avoid|do not add|don.t add|remove) '+feature+r'(?:\s*(?:,|and|or|nor)\s*'+feature+r')*\b',' ',text)
 return re.sub(r'\b(?:outbox (?:icon|logo|illustration|copy|metrics)|no connection indicator)s?\b',' ',text)

def contextual(text,scene,include):""")
route=route.replace(" ms=list(re.finditer(r'\\b(?:'+e['pattern']+r')\\b',text))", " ms=list(re.finditer(r'\\b(?:'+e['pattern']+r')\\b',delivery_scope(text) if e['id']=='outbox' else text))")
route=route.replace("  if has(r'chats?|chatrooms?|messaging", "  full_text=text\n  text=delivery_scope(text)\n  if has(r'chats?|chatrooms?|messaging").replace("  if related(r'(?:send|copy|pass", "  text=full_text\n  if related(r'(?:send|copy|pass")
route=route.replace('|offline sending|unsent messages?', '|offline (?:sending|mode)|unsent messages?')


for card in a:
 if card['id']=='chat':
  card['text']='Keep drafts per conversation and preserve existing reload support. Capture room, draft revision and payload. On success clear only that revision in its original room. Keep newer typing and failed drafts. Respect IME including 229 and configured keys. In compact chat default to Enter for nonblank sends and Shift+Enter for line breaks.'
 if card['id']=='outbox':
  card['text']='Deliver once on a normal reconnect. Bind receipt to room and operation ID. A stale tab typing elsewhere must not erase a queued send. Isolate drafts from the queue. Serialize shared read-merge-write by ID. Simulate lost receipts only in tests. Reconcile before retry.'
 if card['id']=='reviewedits':
  card['text']='Anchor through insertions and duplicate text. Flag lost targets. Apply only the chosen edit. Keep author and location. Integrate review in editor history. Ctrl/Cmd+Z and redo must restore text, anchor and proposal status together. Test accept, type, undo typing, undo review, redo. Keep focus and unrelated typing.'
for folder in ['package','ux-instinct/scripts']:
 (release/folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
 (release/folder/'route.py').write_text(route,encoding='utf8',newline='\n')
with (release/'ux-instinct/references/commands.md').open('a',encoding='utf8',newline='\n') as f:
 f.write("""
### Test the other writer

In tab A, disconnect and queue a unique message. In a tab opened before the send, type in another room. Open a fresh view, reconnect twice and look for one delivered message in A’s room, no copy elsewhere and the unsent draft in B’s room. Isolate transient navigation from durable records. A lock around a stale whole-workspace snapshot still loses changes. Read inside the transaction and apply only the intended operation. Preserve queued work after storage failure and show an honest pending state. Never imply background delivery without a supporting transport.

[Send keys in Zulip](https://github.com/zulip/zulip/blob/23fcb17ac5830165a8925ecb87925f2714e19662/starlight_help/src/content/docs/configure-send-message-keys.mdx) illustrate configurable Enter behavior. [Draft settings in Mattermost](https://github.com/mattermost/mattermost/blob/337442fe8ea6eba5d8e7b5849a5e759d7b880c81/docs/main/end-user-guide/collaborate/send-messages.mdx) distinguish a draft in one view from a synchronized draft. Preserve the existing policy. Avoid storing confidential drafts where the app forbids it.

### Verify keyboard history

In editable prose with two identical phrases, accept the later proposal and type one word. The first undo removes the word. The next reverses the decision and restores the proposal at the correct occurrence. Redo both in order. Keep history local to its document. Preserve native editing, composition, selection and redo shortcuts, including the host’s platform conventions. Prefer an editor transaction with proposal metadata. A key listener alone cannot infer whether typing or a review action came last. Ignore shortcuts in unrelated inputs, during composition or when another handler has consumed them.
""")
with (release/'INSTALL.md').open('a',encoding='utf8',newline='\n') as f:
 f.write('\nVersion 2.11 covers implicit chat outboxes, shared queue writes and keyboard history for review actions.\n')
cases=json.loads((prev/'routing_cases.json').read_text())
cases['avoid']+=['Add a chat outbox icon','Build a chat with no connection indicator','Build an email client with a message outbox','Create a chat app without an outbox or offline sending','Make a chat with no local outbox and no offline mode']
cases['outbox']+=['Make a chat with an offline mode','Support a local outbox for direct messages']
with (release/'test_commands.py').open('a',encoding='utf8',newline='\n') as f:
 f.write("""
class QueueAndHistory(unittest.TestCase):
 def test_outbox(self):
  for key,examples in """+repr(cases)+""".items():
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
""")

sys.path[:0]=[str(root.parent/"research-28"/k) for k in ['','context','focus','language']]
import probes,field_cases,unseen,guide_probe
guide_data=json.loads((root.parent/"research-28"/'language/guide-results.json').read_text(encoding='utf8'))


guide_data=guide_data['cases']
req=json.loads((release/'requests.json').read_text(encoding='utf8'))
m=probes.load(root)
results=dict(legacy=probes.score(m),field=field_cases.run(root),later=unseen.evaluate(root),guides=guide_probe.score(m,guide_data))
(root/'results.json').write_text(json.dumps(results,indent=2))
print('legacy',results['legacy']['errors'][:4])
for k in ['field','later','guides']:print(k,[i for i,r in enumerate(results[k]) if not r.get('passed',r.get('hit'))])
print('catalog',[(k,m.select(q)[0]) for k,q in req.items() if k not in m.select(q)[0]])


if '--package' not in sys.argv:raise SystemExit()
assert not results['legacy']['errors']
assert all(x.get('passed',x.get('hit')) for k in ['field','later','guides'] for x in results[k])

files={k:(release/k).read_bytes() for k in sorted(names)}
with tempfile.TemporaryDirectory() as tmp:
 archive=Path(tmp)/'UX-Instinct-v2.11.zip'
 with zipfile.ZipFile(archive,'w') as z:
  for k,b in files.items():z.writestr(zipfile.ZipInfo(k),b,compress_type=zipfile.ZIP_DEFLATED)
 target=Path(tmp)/'clean'
 with zipfile.ZipFile(archive) as z:z.extractall(target)
 assert all((target/k).read_bytes()==b for k,b in files.items())
 subprocess.run([sys.executable,'-m','unittest','discover'],cwd=target,check=True)
 payload=archive.read_bytes()
 (root/archive.name).write_bytes(payload)
 (root/'manifest.json').write_text(json.dumps(dict(archive=sha(payload),files={k:sha(v) for k,v in files.items()}),indent=2))
 print(sha(payload))


