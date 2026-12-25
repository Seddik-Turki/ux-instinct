from pathlib import Path
p=Path('compare.py')
s=p.read_text(encoding='utf8')
a=' s=responsive(s)'
assert a in s
s=s.replace(a,""" s=responsive(s).replace('</style>', '''#panels .screenActions button:last-child::after{content:"New tab"}@media(max-width:370px){#panels .screenActions button:last-child::after{content:none}}</style>''',1)""").replace('The ↗ button starts an independent copy.', 'Full screen keeps your edits. ↗ opens a fresh copy in a separate tab.').replace('The recorded tests use separate browser tabs.','Use Sizes & gestures to compare recorded steps.')
p.write_text(s,encoding='utf8')
