from pathlib import Path
s=Path('../research-355/measure.py').read_text().replace('len(seen)<16','len(seen)<4').replace('for k in [355,356]:','for k in [359]:').replace('if k==356','if k==359').replace('if (k,n) in seen',"if not n.endswith('nudge') or (k,n) in seen")
Path('measure.py').write_text(s)
