"""Pack the same guides inline for hosts where secondary file reads are unreliable."""
import tempfile,zipfile,re
from pathlib import Path
def build():
 base=Path('skills/ux-instinct')
 doc=(base/'SKILL.md').read_text(encoding='utf8')
 doc=re.sub(r'Read the relevant field guide.*?competing focus targets\.', 'Apply only the relevant field guide below. Skip irrelevant behaviors.', doc,flags=re.S)
 assert '](references/' not in doc
 for name in ('records','input'):
  guide=(base/f'references/{name}.md').read_text(encoding='utf8')
  doc+='\n'+re.sub(r'^#','#'+'#',guide,flags=re.M)
 return doc
if __name__=='__main__':
 with zipfile.ZipFile('ux-instinct.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
  z.writestr('ux-instinct/SKILL.md',build())

