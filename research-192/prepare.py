from pathlib import Path
src=Path('../research-189')
for file in ['check_sequence.py','compare.py','live.py','ballot_test.py']:
 s=(src/file).read_text(encoding='utf8').replace('189','192')
 if file!='ballot_test.py':s='from transfer import *\n'+s
 s=s.replace("['handoff','keys','browser','repeat','confirm','cancel']","[rep+mode for rep in ['one','two'] for mode in modes]").replace("6 if mode=='confirm' else 5","8").replace("mode=='confirm'","mode=='onechatkeys'").replace('==992','==2048')
 s=s.replace('In Night Bus, start a message, switch screenings and return. Reopen and check your draft. Use Recorded test to see how simultaneous edits from two tabs interact. The live panels are independent.','In Night Bus type Amber 715. Switch to Side Streets, type Violet 826 and try Undo twice, then Redo twice. Return to Night Bus and check both drafts after reopening. Try the same in the essays. Use Save where provided.').replace('Recordings use two tabs sharing storage. After closing both, a fresh tab reads the saved draft.','Recorded tests use two screenings in one tab and reopen the original app.').replace('Marquee · ','Marquee · Switching screenings · ')
 Path(file).write_text(s,encoding='utf8')
s=(src/'replay.js').read_text()
s="""let step=0;
function drawSequence(){
 const mode=$('method').value, type=mode.includes('chat')?'chat':'the essay';
 $('story').textContent='Type Amber 715 in '+type+' for Night Bus. Immediately switch to Side Streets and type Violet 826. Try '+(mode.endsWith('keys')?'keyboard shortcuts':'browser history commands')+'.';
 $('move').textContent=(step+1)+' / 8 · '+['Second edit','Undo','Undo again','Redo','Redo again','Back to Night Bus','Reopen Night Bus','Reopen Side Streets'][step];
 """+s[s.index("$('backStep').disabled"):].replace('(confirm?5:4)','7').replace("($('method').value==='confirm'?6:5)",'8')
s+=Path('../research-191/replay.js').read_text().split("$('replay').addEventListener")[1].split("$('method').onchange")[0].join(["$('replay').addEventListener",""])
Path('replay.js').write_text(s,encoding='utf8')
opts=''.join(f'<option value="{rep}{m}">{caption} · {i}</option>' for i,rep in enumerate(['one','two'],1) for m,caption in [('chatkeys','Chat keys'),('essaykeys','Essay keys'),('chatbrowser','Chat browser'),('essaybrowser','Essay browser')])
s=(src/'replay.html').read_text(encoding='utf8')
s=s.split('<option')[0]+opts+'</select>'+s.split('</select>')[1].split('<small')[0].replace('First tab','Screening').replace('Second tab','Content').replace('Found in storage','Focused?')+'<small>Original means unchanged text or an empty draft. Unexpected means the text differs from the original and both expected edits. Watch for Violet 826 on the first Redo. Focus is scored only during the first five steps. Use ← and → on a step button.</small></div>'
Path('replay.html').write_text(s,encoding='utf8')
