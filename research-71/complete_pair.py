import host,study
from pathlib import Path
assert Path('outputs/page-astra-guided.json').exists() and not Path('outputs/page-astra-control.attempt').exists()
host.single_control=True
study.generate('page','gpt-6.2-astra','control')
