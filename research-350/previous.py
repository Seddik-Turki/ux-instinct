from pathlib import Path
import sys
sys.path.insert(0,str(Path('../research-347').resolve()))
source=Path(sys.argv.pop(1)).read_text(encoding='utf8')
exec(source)
