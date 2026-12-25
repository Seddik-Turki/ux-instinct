from pathlib import Path
p=Path('../research-85')
s=(p/'host.py').read_text().replace('81/UX-Instinct-v2.16.5','86/UX-Instinct-v2.17.0').replace('ab1f0c3e176894b14d1798fe42420acdccdbd6e49065ea133cc7ebbe846e4779','c15ba53570cd0e78c7a27fb4b9e38533f60b96e6fe98cff5ea0b5d250c736699')
Path('host.py').write_text(s)
s=(p/'study.py').read_text()
s=s[:s.index('tasks=')]+"""tasks={'rack1':get(root/'brief.txt').strip(),'rack2':get(root/'brief.txt').strip()}
models=['gpt-6.2-astra','gpt-6.1-sol']
plan=[(k,m,a) for i,k in enumerate(tasks) for j,m in enumerate(models) for a in (['inline','control'] if i==j else ['control','inline'])]
"""+s[s.index('def prompt'):]
s=s.replace("str(folder/'route.py')]","str(folder/'route.py'),'hook-inline']")
s=s[:s.index('   if hint:')]+"""   assert hint and 'python' not in hint
"""+s[s.index('   if hint:msg'):]
Path('study.py').write_text(s)
