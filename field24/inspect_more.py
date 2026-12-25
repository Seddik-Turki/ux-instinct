from quote import *
import browser
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  for _ in range(90):
   todo=[]
   for j in jobs():
    u=j['id']
    if j['app'] not in ids or P('quote',u+'.json').exists():continue
    if P('runs',u+'.json').exists():todo.append(j)
   for j in todo:run_quote(b,j)
   if len(list(P('quote').glob('*.json')))==36:break
   time.sleep(6)
  b.close()
