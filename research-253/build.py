from pathlib import Path
old=Path('../research-250')
spec="""tap=['selected','moved','undo','redo']
drag=['start','preview','resized','tiny','release','undo','redo']
fields={'canvas':tap,'list':tap,'narrow':drag,'fixed':drag}
pictures=['selected','moved','preview','resized','tiny']
"""
def get(file):return (old/file).read_text(encoding='utf8').replace('250','253')
def put(file,s):Path(file).write_text(s,encoding='utf8')
s=get('compare.py')
s=s[:s.index('sys.path.insert')]+'from common import *\nrows=[]\n'+spec+"for n,title,word in [(253,'Switchyard','pyramid')]:\n"+s[s.index(' for i in (1,2)'):]
s=s.replace("lab/str(n)/","out/").replace("for k in ['preview','resized','tiny']","for k in fields[mode] if k in pictures").replace("    meta=read(f.with_suffix('.json'))","    meta=matches(f)\n    assert meta['hint']==('' if arm=='control' else get(root/'revised.txt').strip())")
s=s[:s.index('   task=f')]+"""   task='Click the blue pyramid in the park. Try Right, Undo and Redo. Repeat from the obstacle list. In the replay, compare dragging at a fixed width with narrowing the window mid-drag.'
"""+s[s.index('   rows.append'):]
s=s.replace('Quick arrow turns','Park layout').replace('Round 253 · Park layout','Round 253 · Switchyard').replace('Follow-up on existing generated apps. Use Solo and click inside the app to test its keys. Votes here are separate from the earlier design comparisons.','Rate the design first. Choose A or B at the top to give one park the whole width. The replay uses the original files.')
put('compare.py',s)
s=get('replay.html')
s=s[:s.index('<option')]+"""<option value="canvas">Click in park</option><option value="list">Pick from list</option><option value="narrow">Resize mid-drag</option><option value="fixed">Fixed width</option>"""+s[s.index('</select>'):]
put('replay.html',s.replace('>Red<','>Ramp<').replace('>Blue<','>Pyramid<').replace('>Yellow<','>Rail<').replace('keyboard trial','park view'))
s=get('replay.js')
s="""const cues={};
for (const mode of ['canvas','list']) cues[mode]=[mode==='list'?'Click the pyramid in the obstacle list.':'Click the blue pyramid on the ground.','Press Right once.','Undo with Ctrl+Z.','Redo with Ctrl+Shift+Z.'];
for(const mode of ['narrow','fixed'])cues[mode]=['Start at 1280 pixels wide.','Drag the pyramid 45 pixels right and 21 down. Keep holding.',mode==='fixed'?'Hold still.':'Narrow the window to 1040 pixels. Keep holding.','Move two more pixels right.','Release the button.','Undo with Ctrl+Z.','Redo with Ctrl+Shift+Z.'];
"""+s[s.index('let step='):]
put('replay.js',s.replace("const key=({1:","const key=['canvas','list'].includes(mode)?['selected','moved'][step]:({1:"))
put('ballot_test.py',get('ballot_test.py'))
s=get('verify.py')
s=s[:s.index('groups=')]+spec+s[s.index('with sync_playwright'):]
s=s.replace('range(8)','range(4)').replace('n=218 if i<4 else 227',"n='outputs'").replace('groups.items()','fields.items()').replace("if key in ['preview','resized','tiny']:","if key in pictures:").replace('count==512','count==352').replace('pairs=8','pairs=4')
put('verify.py',s)
