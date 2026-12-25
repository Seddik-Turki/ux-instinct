from pathlib import Path
s=Path('compare.py').read_text(encoding='utf8')
s=s.replace('for i in [1,2]:','for i in [1]:').replace('for model in models:', 'for model in models[:1]:').replace("lab/'Review.html'","lab/'sample.html'")
assert "lab/'Review.html'" not in s
exec(s)
