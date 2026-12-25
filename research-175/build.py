from pathlib import Path
import re
def load(f):return (Path('../research-169')/f).read_text(encoding='utf8').replace('169','175').replace("['normal','return']","['tap','hold']")
def save(f,s):Path(f).write_text(s,encoding='utf8')
s=load('samples.py')
save('samples.py',s[:s.index('  if mode')]+"""  def state(k):
   pos,title=r[k]
   status='Closed' if title is None else 'Original' if title==r['start'][1] else 'Edited' if title==r['typed'][1] else 'Other'
   return [status,', '.join(format(x,'.2f') for x in pos[1])]
  result[mode]=[state(k) for k in ['start','typed','move','return','textUndo','sceneUndo','textRedo','final']]
 return result
""")
save('ballot_test.py',load('ballot_test.py'))
save('live.py',load('live.py'))
save('check_sequence.py',load('check_sequence.py').replace("mode=='return'","mode=='hold'"))
save('replay.html',re.sub('<option.*?</select>','<option value="tap">Tap Right</option><option value="hold">Hold Right</option></select>',load('replay.html')).replace('Coordinates in metres.','Kiln X and Z in metres. Closed means the title field is hidden.'))
s=load('replay.js')
s=s[:s.index(' const actions')]+""" const actions=['Start','Rename',mode==='hold'?'Hold Right':'Tap Right','Focus title','Undo title','Undo move','Redo title','Redo move and check title']
 $('story').textContent='Append Fine to the layout name. Move the kiln. Return to the name and undo there first. Then undo the movement from the equipment list. Redo both in the same order.'
 $('metric1').textContent='Title'
 $('metric2').textContent='Kiln X, Z'
"""+s[s.index("  $('move')"):]
save('replay.js',s)
s=load('compare.py')
s=s[:s.index("   task=")]+"""   task='Add Fine at the end of the layout name. Select the kiln and press Right. Return to the title and undo. Select the kiln again and undo. Redo first in the title and then on the kiln.'
"""+s[s.index("   rows.append"):]
save('compare.py',s.replace('To compare a precise five-keydown hold, use the recorded steps.','Use the recorded steps to compare a tap with a five-keydown hold.').replace('Bayline · ','Bayline · Title and movement · '))
