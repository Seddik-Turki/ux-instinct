from pathlib import Path
s=Path('../research-107/results.py').read_text(encoding='utf8')
s=s.replace("variant='compact'","variant=('packaged','pinned')").replace("('control','durable',variant)","('control',*variant)").replace("==32","==40").replace("'frozen-unit.log',","'versions.py','intervene.py','wording.json','routing.py','audit.py',").replace("target='Version-history-'","target='Drafts-'")
s=s.replace(" h=fetch", """ held=result(f,'intervene')
 assert held['valid'] and not held['errors']
 assert held['before'][0][1]==a and held['during'][1][1]==b
 assert any(k[0]=='click' for k in held['event'])
 h=fetch""")
s=s.replace('row=dict(app=name,','row=dict(app=name,stableWhileHeld=held["during"][0][1]==a,finalAfterHeld=held["correct"],')
s=s.replace("  row.update(exactPrevious", """  assert m['hint']==get(work/('packaged.txt' if name.endswith('packaged') else 'proposed.txt')).strip()
  row.update(exactPrevious""")
s=s.replace("    z.write(f,'evidence/'+f.name)","""    z.write(f,'evidence/'+f.name)
  for key in ['click','restart','intervene']:
   for m in ['astra','sol']:
    n='cue-'+m+'-control'
    z.writestr('evidence/'+n+'.'+key,json.dumps(result(item(n),key)))""")
Path('results.py').write_text(s,encoding='utf8')
