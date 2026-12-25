from commission import *
from compare import app,lab,responsive,base64
import textwrap
labels=dict(covers='Compare bindings',books='Two commissions',message='Close and send',drag='Drag interruption',layout='Screen widths',held='Hold an arrow key',empty='Before moving',taps='Two taps',text='Condition report')
steps=['Start writing','Focus control','Check pose','Undo','Redo','Return to text','Reload']
num=root.name.split('-')[-1]
s=get(root.parent/'research-385/gallery_build.py')
s=s[s.index('def build():'):].replace('385',num).replace('blur'+num,'roof'+num).replace('Interruption ·','Folio ·').replace('Interrupted drags','Folio').replace('Start a chat draft. Drag an arm and press Ctrl+Z. Check what changed. Drag again, press Escape and release. Can you redo the first move?', 'Edit a report and start a message. Switch commissions and come back. Try dragging the cover and pressing Escape, then try Undo after an angle change.').replace('Replay shows native browser tests from the Pendular builds in round 382.', 'Replay shows recorded Edge tests on these apps.').replace("Path('visual.js').write_text(get(root/'visual.js'),encoding='utf8')",'')
exec(s.replace('zip(stages,steps)','groups[m]').replace('for m in modes','for m in groups'))



