from pathlib import Path
base=Path('../research-510')
s=(base/'resize.py').read_text().replace('study=sys.argv[1]',"from patches import patch\nstudy='504'").replace("if not n.endswith(('control','nudge')):continue","if not n.endswith('sol-nudge'):continue")
s=s.replace("  if path.exists():continue","""  fresh=dest/f.name
  fresh.write_bytes(patch(n,get(f)).encode())
  info=dict(output=sha(fresh.read_bytes()),parent=matches(f)['output']);info.update(app=matches(f)['app'],prompt=matches(f)['prompt']);fresh.with_suffix('.json').write_text(json.dumps(info));f=fresh
  if path.exists():continue""")
s=s.replace("source=matches(f)['output']", "source=info['output']")
Path('resize.py').write_text(s)

