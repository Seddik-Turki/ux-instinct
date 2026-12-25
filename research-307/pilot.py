from pathlib import Path
s=Path('compare.py').read_text()
s=s.replace('for i in (1,2):','for i in (2,):').replace('for model in models:',"for model in [models[1]]:").replace("for arm in ('control','nudge'):","for arm in ('control','control'):").replace("Path('Review.html')","Path('sample.html')")
exec(s)
