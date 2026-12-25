"""Follow-up on native invocation. Uses the single-file package."""
import native,bundle,tempfile
from pathlib import Path
native.root=Path('inline')
native.root.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir='.') as d:
 native.run.S=Path(d)
 (native.run.S/'SKILL.md').write_text(bundle.build(),encoding='utf8')
 for job in [('viewer','both',True),('editor','both',True),('landing','both',True),('viewer','both',False),('dashboard','both',True)]:
  native.generate(*job)

