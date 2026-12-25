from pathlib import Path
s=Path('live.py').read_text(encoding='utf8')
line="  r['fresh']=m.get_attribute('data-testold') is None\n"
s=s.replace(line,'').replace("  r['draft']=m.input_value()",line+"  r['draft']=m.input_value()")
Path('live.py').write_text(s,encoding='utf8')
s=s.replace('for i in range(4):','for i in [1]:').replace("Path('live'+sys.argv","Path('split'+sys.argv")
Path('split_live.py').write_text(s,encoding='utf8')
