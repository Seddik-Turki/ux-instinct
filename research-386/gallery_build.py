from results import *
from compare import app,lab,responsive,base64
import textwrap
labels=dict(held='Hold Right Arrow',empty='Before moving')
steps=['Start writing','Focus angle','Check pose','Undo','Redo','Return to text']
s=Path('../research-385/gallery_build.py').read_text()
exec(s[s.index('def build():'):].replace('385','386').replace('blur386','keys386').replace('Interruption ·','Keyboard ·').replace('Interrupted drags','Angle controls').replace('Start a chat draft. Drag an arm and press Ctrl+Z. Check what changed. Drag again, press Escape and release. Can you redo the first move?', 'Start a chat draft. Focus the cobalt angle control and hold Right Arrow. Try Ctrl+Z, check the arm and draft, then try Ctrl+Shift+Z.'))
