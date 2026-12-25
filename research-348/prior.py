from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-343').resolve()))
name=sys.argv.pop(1)
exec(Path('../research-347',name).read_text(encoding='utf8'))
