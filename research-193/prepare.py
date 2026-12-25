from pathlib import Path
src=Path('../research-192')
prev=Path('../research-189')
def copy(f,s):Path(f).write_text(s,encoding='utf8')
def get(f):return f.read_text(encoding='utf8')
copy('selectors.json','{}')
copy('exercise.py',get(prev/'exercise.py').split('def begin(')[0])
copy('workflow.py',get(prev/'workflow.py').split('def commit(')[0])
for f in ['child-storage.js','preview.py','bridge.py','panel.py']:copy(f,get(prev/f))
s=get(src/'transfer.py').replace("src=here.parent/'research-189'","src=here").replace("else 'Unexpected'","else (v[:36] or 'Empty') if chat else 'Changed'").replace('essay','prose')
s=s.replace('  base=t.input_value()',"""  base=t.input_value()
  assert (base=='' if chat else bool(base.strip())),repr(base[:40])
  r.setdefault('baseline',[]).append(sha(base.encode()))""")
copy('transfer.py',s)
copy('boundary.py',get(src/'boundary.py'))
copy('handoff.py',get(prev/'handoff.py').replace('Need 2 reels','Next paragraph').replace('for name in cfg:', 'for name in cfg:'))
s=get(src/'compare.py').replace('192','193').replace("('Review','control'),('Revision','prior')","('Review','control')").replace('Marquee · Switching screenings','Palabra · Translation desk').replace('Night Bus','The Orchard').replace('Side Streets','Low Tide').replace('screenings','chapters').replace('essays','translations').replace('Some previews use shadow DOM editors for sandbox compatibility. ','')
copy('compare.py',s)
s=get(src/'panelcheck.py').replace('192','193')
s=s[:s.index("  if name=='show2-astra-nudge'")]+s[s.index("  return getloc(fr,'chat'"):]
s=s.replace("expect=[v['prefix'] for v in read(here/(name+'.detail.chatkeys'))['detail']][:6]","expect=['' if v[1]=='Original' else v[1] for v in read(here/(name+'.one.chatkeys'))['steps'][:6]]")
copy('panelcheck.py',s)
s=get(src/'check_sequence.py').replace('192','193').replace("['Review','Revision']","['Review']").replace("['detailchatkeys','detailchatbrowser','typechatkeys']","['handoff']").replace("range(8)","range(5 if mode=='handoff' else 8)").replace("mode=='detailchatkeys'","mode=='onechatkeys'").replace('2816','1104')
copy('check_sequence.py',s)
copy('ballot_test.py',get(Path('ballot_test.py')).replace('191','193'))
s=get(src/'samples.py').split(" for mode in ['detail.")[0]+""" r=read(f.with_suffix('.handoff'))
 assert r['source']==matches(f)['output'] and not r.get('issue') and not r['errors']
 result['handoff']=[[r[k]['draft'],str(r[k]['copies']),'Yes' if r[k]['sent'] else 'No'] for k in ['before','typed','reopened','online','final']]
 return result
"""
copy('samples.py',s)
s=get(src/'replay.html')
s=s[:s.index('<option')]+s[s.index('<option value="onechatkeys">'):]
s=s.replace('</select>','<option value="handoff">Offline Send</option></select>').replace('essay','prose').replace('Essay','Translation').replace('Screening','Chapter')
copy('replay.html',s.split('<small>')[0]+'<small id="explain"></small></div>')
s=get(src/'replay.js').replace('Night Bus','The Orchard').replace('Side Streets','Low Tide').replace('the essay','the translation').replace('step===7','step===count-1').replace('%8',"%records[index].samples[0][$('method').value].length")
s=s.replace("$('backStep').disabled", """const offline=mode==='handoff', count=offline?5:8;
 const headings=offline?['Version','Draft','First in chat','Next posted?']:['Version','Chapter','Content','Focused?'];
 $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=headings[i]);
 $('explain').textContent=offline?'Look for one copy of Signal 419 after reconnecting. Next paragraph should remain private.':'Original means the starting translation or an empty draft. Focus is scored during steps 1–5. Use the left and right arrows on a step button.';
 if(offline){
 $('story').textContent='Send Signal 419 offline and type Next paragraph without clicking. Close and reopen the app, reconnect and reopen again.';
 $('move').textContent=(step+1)+' / 5 · '+['Before Send','Type immediately','Reopen','Reconnect','Reopen again'][step];
 }
 $('backStep').disabled""")
copy('replay.js',s)
