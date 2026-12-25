from pathlib import Path
src=Path('../research-479')
s=(src/'trial.py').read_text().replace('research-475','research-497')
s=s[:s.index(" if n=='repair'")]+s[s.index(' return out/'):]
Path('trial.py').write_text(s)
s=(src/'evidence.py').read_text(encoding='utf8').replace("'diagnostic' if n=='repair' else ","").replace("result['full']=all", "result['full']=not result['errors'] and all")
Path('evidence.py').write_text(s,encoding='utf8')

