from pathlib import Path
s=Path('compare.py').read_text()
s=s.replace("   for arm in ('control','nudge'):","   if not all((out/(name+'-'+a+'.narrow')).exists() for a in ['control','nudge']):continue\n   for arm in ('control','nudge'):").replace('Review.html','partial.html')
exec(s)
print(len(rows))
