from gallery import *
old=root.parent/'actions'
apps=[]
for path,arm in [(old,'control'),(root,'skill')]:
 f=path/'pilot'/('notes-sol-'+arm+'.html')
 m=json.loads(f.with_suffix('.json').read_text())
 assert hashlib.sha256(f.read_bytes()).hexdigest()==m['output']
 apps.append(wrap(f.read_text(encoding='utf8')))
assert (old/'pilot/notes-sol-draft.html').read_bytes()==(out/'notes-sol-draft.html').read_bytes()
records=[dict(id='proof-replay',label='Proof · recovery',model=m['model'],task='Edit a paragraph in Loom studies, then switch to Repair log. Return to the first notebook and restore a snapshot. Can you find both the older paragraph and your new wording?',apps=apps)]
s=(old/'gallery.template.html').read_text(encoding='utf8').replace('First impressions','Writing recovery').replace('2.10 &nbsp;', '2.10.5 &nbsp;').replace('Apps use temporary isolated storage.', 'The control is reused from the first trial. Each side simulates storage and exclusive locks in its own frame. This page tests one tab per side.').replace('ux-instinct-28-votes','proof-2105-votes')
(root/'Proof.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')


