from pathlib import Path
def get(f):return (Path('../research-126')/f).read_text(encoding='utf8')
def save(f,s):Path(f).write_text(s,encoding='utf8')
s=get('compare.py').replace('from preview import *','from source import *').replace('from samples import samples','from timeline import samples').replace('126-','129-').replace('Round 126','Round 129').replace("get(root/'replay.","get(local/'replay.")
s=s[:s.index("   task=")]+"""   task='Go offline. In Ember Loaf send “Ready 846” twice on purpose. Switch to Lemon Cloud and send “Again 325” once. Type “Pending 702” without sending it. Reopen and return to Lemon Cloud, reconnect, then check both chats. Did your unsent text stay where you left it?'
"""+s[s.index('   rows.append'):]
s=s.replace('Try Up and Down on the yield. Use the recorded tests to check undo and recovery.','Try the task below or step through the recorded test.')
save('compare.py',s)
s=get('replay.html')
s=s[:s.index('<select')]+'<span>Offline messages</span>'+s[s.index('</select>')+9:]
s=s.replace('id="metric1"','id="metric1"').replace('Highlighted cells changed since the last step.','Highlighted values changed. Counts reflect visible chat entries, including any pending entries.')
save('replay.html',s)
s=get('replay.js')
s=s[:s.index(' const recipe')]+""" const actions=['Ember · First send','Ember · Send again','Lemon · Send and type draft','Lemon · Reopen','Lemon · Reconnect twice','Ember · Return','Ember · Reopen again','Lemon · Return'];
 $('story').textContent='Each row counts Ready and Again in the current chat. Expect 2 / 0 in Ember and 0 / 1 in Lemon after reconnecting. Pending 702 should stay in Lemon.';
 $('metric1').textContent='Ready / Again';
 $('metric2').textContent='Draft';
 """+s[s.index("$('move').textContent"):]
s=s.replace("[$('method').value]",".rooms").replace(' / 4 ·',' / 8 ·').replace('===3','===7').replace('%4','%8')
s=s[:s.index("$('method').onchange")]+s[s.index("$('backStep').onclick"):]
save('replay.js',s)
s=get('check_sequence.py').replace('from common import *','from source import *').replace('from samples import','from timeline import').replace('/126/','/129/').replace("for mode in ['tabs','recipe','queue','keyboard','native','arrows']:","for mode in ['rooms']:").replace("     p.select_option('#method',mode)","").replace('for t in range(4)','for t in range(8)').replace("mode=='recipe'","mode=='rooms'").replace('==384','==128')
save('check_sequence.py',s)
save('ballot_test.py',get('ballot_test.py').replace('126/','129/'))
