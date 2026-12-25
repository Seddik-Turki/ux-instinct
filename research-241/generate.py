from pathlib import Path
import re
def original(n):return Path('../research-234',n).read_text(encoding='utf8')
def write(n,s):Path(n).write_text(s,encoding='utf8')
s=original('compare.py').replace('from transfer import *','from observed import *').replace('from samples import samples','').replace('234','241')
s=re.sub("   task=.*","   task='Type Signal 419 in chat. Undo it, edit the floral brief and save where offered. Return to chat and try Redo. Does the message come back without affecting the brief?'",s)
s=s.replace('Event floristry','Draft history').replace('Recorded tests use two projects in one tab and reopen the original app.','Recorded tests use one project in a fresh tab per scenario.')
write('compare.py',s)
s=original('check_sequence.py').replace('from transfer import *','from observed import *').replace('from samples import samples','').replace('234','241').replace('2768','448').replace('onechatkeys','pending')
s=re.sub('    for mode in .*','    for mode in modes:',s)
s=re.sub('     for t in range.*','     for t in range(7):',s)
write('check_sequence.py',s)
write('ballot_test.py',original('ballot_test.py').replace('234','241'))
s=original('replay.html')
s=re.sub('<option.*</select>','<option value="pending">Redo after editing</option><option value="changed">Undo after editing</option><option value="same">No changes to brief</option><option value="plain">Chat alone</option></select>',s)
write('replay.html',s.replace('Project</th><th>Content</th><th>Focused?', 'Draft</th><th>Chat focus</th><th>In log?'))
write('replay.js',"""let step=0;
function drawSequence(){
 const mode=$('method').value, count=7, pending=mode==='pending';
 const middle={plain:'Leave the brief alone.',same:'Open the brief and leave it unchanged.',changed:'Edit the brief.',pending:'Edit the brief.'}[mode];
 $('story').textContent='Type Signal 419 in chat. '+(pending?'Undo the draft. ':'')+middle+(mode==='plain'?'':' Save where offered.')+' Test the history in chat.';
 $('move').textContent=(step+1)+' / 7 · '+['Type in chat',pending?'Undo draft':'Before test',mode==='plain'?'Wait':'After brief',pending?'Redo':'Undo',pending?'Undo':'Redo',pending?'Redo again':'Final draft','Reopen'][step];
 $('explain').textContent='The message should remain private. Gold marks changes. Use Left and Right while a replay button has focus.';
"""+original('replay.js')[original('replay.js').index(" $('backStep').disabled=step===0;"):])
