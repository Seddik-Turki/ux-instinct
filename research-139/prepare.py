from pathlib import Path
source=Path('../research-135')
for name in 'common exercise frames inspect_ui opaque scan select_app workflow queued scale probe supplement traverse ime_trace twotabs movement small startup layout hitDraft heights recheck retire roundtrip report live ballot_test compare samples check_sequence monitor'.split()+['child-storage.js','replay.html','replay.js']:
 f=name if '.' in name else name+'.py'
 s=(source/f).read_text(encoding='utf8')
 if name=='monitor':s=s.replace('==12','==8').replace('range(520)','range(800)')
 if name=='scan':s=s.replace('price|total','batch|soil|cost|plant|price|total')
 if name in ('live','ballot_test','compare','check_sequence','report'):
  s=s.replace('135/','139/').replace('135-','139-').replace('Round 135','Round 139').replace("['Review','Revision']","['Review']").replace("[('Review','control'),('Revision','prior')]","[('Review','control')]").replace('2.17.24','2.17.25')
 if name in ('compare','samples','replay.html','replay.js'):
  for a,b in [('Inkroom','Glasshouse'),('Tide Pool','Velvet Basil'),('Job editing','Batch editing'),('job','batch'),('batchs','batches'),('Notes','Care'),('notes','care instructions')]:s=s.replace(a,b)
 if name=='samples':s=s.replace("'roundNative']","'roundNative','interrupt']").replace(' return dict(roundKey=',""" u=read(f.with_suffix('.interruption'))
 def checkpoint(k):
  return [str(u[k]['first'])+' / '+str(u[k]['second']),u[k]['draft'] or 'Empty'] if k in u else ['Unavailable','Unavailable']
 return dict(interrupt=[checkpoint(k) for k in ['other','restart','final1','final2']],roundKey=""")
 if name=='replay.html':s=s.replace('</select>','<option value="interrupt">Close while offline</option></select>')
 if name=='replay.js':
  s=s.replace(' const actions=',""" const interrupted=mode==='interrupt';
 const actions=interrupted?['Fern before close','Fern reopened','Basil after reconnect','Fern after reconnect']:""")
  for key,v in [('story','Send Ready 846 twice in Basil and Again 325 once in Fern while offline. Leave Pending 702 unsent in Fern. Reopen, reconnect twice and reopen again. Counts show Ready / Again in the visible conversation.'),('metric1','Ready / Again'),('metric2','Draft')]:
   expr="$('"+key+"').textContent="
   s=s.replace(expr,expr+"interrupted?'"+v+"':")
 if name=='check_sequence':s=s.replace("'roundNative']","'roundNative','interrupt']").replace('1664','896')
 if name=='report':
  s=s.replace("arms=['control','prior','nudge']","tests['Close while offline and reconnect']='interruption.pass'\narms=['control','nudge']").replace('| 2.17.23 |','').replace('Without  2.17.25','Without | 2.17.25').replace('|---|---:|---:|---:|','|---|---:|---:|').replace('1664','896')
  s=s[:s.index("Path('README.md').write_text")]+"""Path('README.md').write_text('# Glasshouse · Nursery log\\n\\n[Blind comparison](http://127.0.0.1:48731/139/Review)\\n\\n'+get(root/'protocol.md')+'\\n\\n'+'\\n'.join(table)+'\\n\\n'+get(root/'notes.md'),encoding='utf8')
"""+s[s.index("with zipfile.ZipFile('Inkroom"):]
  s=s.replace('Inkroom-135.zip','Glasshouse-139.zip').replace("root/'original-probe.csv',","").replace("if f.parent==out and f.suffix in ['.attempt','.json']:continue","if f.parent==out and f.suffix=='.attempt':continue")
 Path(f).write_text(s,encoding='utf8')
Path('preview.py').write_text("""from common import *
def preview(f):
 return render(get(f)).replace('</script>',get(root/'child-storage.js')+'</script>',1)
""")
s=Path('../research-129/outbox.py').read_text().replace('from source import *','from exercise import *').replace("dest=local/(name+'.json')","dest=out/(name+'.interruption')").replace('if len(sys.argv)>1','if cfg[name].get("startupError") or len(sys.argv)>1')
Path('interrupt.py').write_text(s)
if not Path('selectors.json').exists():Path('selectors.json').write_text('{}')

