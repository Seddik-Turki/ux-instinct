from pathlib import Path
base=Path('../research-107')
s=(base/'restore.py').read_text(encoding='utf8')
s=s[:s.index(" if name.endswith('compact')")]+""" from versions import browse
 texts=browse(p,name,original)
 r['choices']=[x[:30] for x in texts]
"""+s[s.index(' t.wait(p,900)'):]
Path('restore.py').write_text(s,encoding='utf8')
s=(base/'history.py').read_text(encoding='utf8')
s=s[:s.index(" if name=='cue-sol-bound'")]+""" from versions import browse
 return browse(p,name)
"""+s[s.index("if __name__=="):]
s=s.replace("source=work if name.endswith('compact') else work.parent/'research-105'","source=work")
Path('history.py').write_text(s,encoding='utf8')
