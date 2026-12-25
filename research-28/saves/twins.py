from collision import *
base=root.parent/'focus'
s=(base/'twins.py').read_text(encoding='utf8')
bridge=s.split('bridge="""')[1].split('"""')[0]
bridge=bridge[:bridge.index("addEventListener('load'")]+'})();</script>'
apps=[]
for arm in ['control','skill']:
 f=root.parent/'actions/pilot'/('notes-sol-'+arm+'.html')
 assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads(f.with_suffix('.json').read_text())['output']
 src=wrap(f.read_text(encoding='utf8'))
 apps.append(re.sub(r'<script>.*?</script>',lambda m:bridge,src,count=1,flags=re.S))
s=(base/'twins.template.html').read_text(encoding='utf8')
s=s.replace('Plotline','Proof').replace('One film, two tabs','One notebook, two tabs').replace('two-tabs.csv','proof-tabs.csv').replace('form revisions. The harness opens the first entry in each tab and simulates shared storage','editor revisions. This page simulates shared storage').replace('Saved entries will appear here after you save.','Saved notes will appear here when you edit.')
s=re.sub('<p>Both tabs.*?</p>','<p>Choose <b>Loom studies</b> in both tabs. Replace the note body in tab 1 with <b>Amber thread</b>. Wait for the saved list below, then type <b>Blue thread</b> in tab 2. Can you find both edits? Restart and try two different notebooks. Repeat on the other version.</p>',s)
s=s.replace('if(!Array.isArray(rows))return;', 'rows=rows?.notes;if(!Array.isArray(rows))return;').replace("row.title+' — '+(row.needs||'No notes')","row.book+' / '+row.title+' — '+(row.body||'Empty').slice(0,100)").replace('Saved entries · ','Saved notes · ')
(root/'Proof-tabs.html').write_text(s.replace('__APPS__',json.dumps(apps).replace('<',r'\u003c')),encoding='utf8')

