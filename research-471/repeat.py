from evidence import *
with browser() as b:
 for n in sys.argv[1:] or cfg:
  pairdata=[inspect_case(out/(n+'.html'),m)[1] for m in scenarios]
  if any(pairdata[0][k]!=pairdata[1][k] for k in ['selected','resume','typed','undo','redo','plan']) or any(None in read(folder/f'{n}.{m}.1.json')['select']['selection'] for m in scenarios):
   for m in scenarios:run_case(b,n,m,2)
