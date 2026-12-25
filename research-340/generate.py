from pathlib import Path
s=Path('../research-339/build.py').read_text()
s=s[:s.index(' def swap')]+Path('changes.txt').read_text()+s[s.index('for f in base'):]
s=s.replace("if f.name!='build.py':","if f.name not in ['generate.py','build.py']:")
Path('build.py').write_text(s.replace('339','340').replace('336','339').replace('334','336').replace('2.17.82','2.17.83').replace('2.17.81','2.17.82').replace('6361ab296ef03faa69ad05a62085a5ca3acbc0ed9168f24d93dd6b0d115f65a6','4debe97b2d69d0eb1e4f0f41d2653fc71a8f8144d6c31f06615a9a00369ac5c3'))
