from pathlib import Path
p=Path('probe.py')
s=p.read_text()
s=s.replace('   if len(nums)>=2:',r'''   axes=re.findall(r'\b[xz]\s*[:=]?\s*([-+]?\d+(?:\.\d+)?)',sub)
   if len(axes)>=2:nums=axes
   if len(nums)>=2:''')
p.write_text(s)

