from pathlib import Path
src=Path('../research-97')
s=(src/'suite.py').read_text(encoding='utf8').replace('from build import *',"""from overlap import *
here=work
files={k:[None,item(k)] for k in cfg if k.endswith('delta')}""")
Path('guard.py').write_text(s,encoding='utf8')
s=(src/'reload.py').read_text(encoding='utf8').replace('from suite import *','from guard import *')
Path('reopen.py').write_text(s,encoding='utf8')
s=(src/'scout.py').read_text(encoding='utf8').replace('from build import *','from overlap import *\nout=work/"outputs"').replace('*-isolated.html','*-delta.html').replace('matches(f)','verify(f)')
Path('scout.py').write_text(s,encoding='utf8')
s=(src/'ballot_test.py').read_text().replace('97/','99/')
Path('ballot_test.py').write_text(s)

