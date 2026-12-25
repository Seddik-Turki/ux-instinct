from pathlib import Path
def get(p):return Path(p).read_text(encoding='utf8')
def save(p,s):Path(p).write_text(s,encoding='utf8')
s=get('../research-117/compare.py').replace('from common import *','from samples import *').replace('117','127').replace('127/outputs','117/outputs')
s=s[:s.index("   task=")]+"""   task='Click Kiln. Tap Right, undo once, then drag the kiln and press Escape before release. Can you redo the keyboard move? Repeat with a completed drag. Redo should leave the new placement alone. The optional buttons simulate interruptions during a drag.'
"""+s[s.index('   rows.append'):]
s=s.replace('apps=apps,task=task','apps=apps,task=task,samples=[samples(out/(name+"-"+a+".html")) for a in [base,new]]').replace("build('Revision','prior','nudge')",'')
s=s.replace(" Path(page+", """ s=s.replace('</details>',get(Path('replay.html'))+'</details>',1).replace('function load(){',get(Path('replay.js'))+'\\nfunction load(){step=0;drawSequence();')
 s=s.replace('</style>','#replay{max-width:620px;background:#fff;padding:12px;margin-top:12px}#frames td, #replay th{padding:4px 14px;text-align:left}#replay .changed{background:#ffefb9;color:#462e08}</style>')
 Path(page+""")
save('compare.py',s)
s=get('../research-126/replay.html')
s=s[:s.index('<option')]+'<option value="escape">Escape</option><option value="capture">Lost capture</option><option value="blur">Focus loss</option><option value="commit">Finish drag</option>'+s[s.index('</select>'):]
save('replay.html',s.replace('These recordings are independent of the live apps below.','A dash means the first undo failed, so the test stopped. Coordinates in metres.'))
s=get('../research-126/replay.js')
s=s[:s.index(' const recipe')]+""" const mode=$('method').value;
 const actions=['Start','Right','Undo','During drag',{escape:'Escape',capture:'Capture released',blur:'Focus lost',commit:'Drop'}[mode],'Redo','Undo again']
 $('story').textContent='Watch the kiln coordinates. After cancelling, Redo should restore the Right move. After dropping, Redo should keep the new position.';
 $('metric1').textContent='X';
 $('metric2').textContent='Z';
 """+s[s.index("$('move').textContent"):]
save('replay.js',s.replace('===3','===6').replace('%4','%7').replace('/4','/7').replace('of 4','of 7'))
s=get('../research-126/check_sequence.py').replace('from common import *','from samples import *').replace('from exercise import marker,draft','').replace('/126/','/127/').replace("'tabs','recipe','queue','keyboard','native','arrows'","'escape','capture','blur','commit'").replace('range(4):\n      assert','range(7):\n      assert').replace("mode=='recipe'","mode=='escape'").replace('==384','==448')
save('check_sequence.py',s)
save('ballot_test.py',get('../research-126/ballot_test.py').replace('126/','127/'))
