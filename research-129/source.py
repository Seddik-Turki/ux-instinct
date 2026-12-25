from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-126').resolve()))
from exercise import *
from preview import preview
local=Path(__file__).resolve().parent

cfg['show1-sol-nudge'].update(send='.send:visible',log='.transcript:visible')
