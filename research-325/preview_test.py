from compare import *
args=sys.argv[1:]
if args[0]=='build':
 s=get(lab/'compare.py').replace('for i in [1,2]:','for i in [2]:').replace('for model in models:', 'for model in models[:1]:').replace("for arm in ['control','nudge']:","for arm in ['nudge','nudge']:").replace("lab/'Review.html'","lab/'sample.html'")
 exec(s)
else:
 s=get(lab/'verify.py').replace('range(4)','range(1)').replace('for j in [0,1]:','for j in [side]:').replace("lab/'Review.html'","lab/'sample.html'").replace("'prep' if", "'probe' if")
 sys.argv.append('--prep')
 if args[0]=='note':
  exec(get(lab/'note.py').replace("s=Path('verify.py').read_text()","").replace("('prep' if","('probe' if"))
 else:exec(s)
