from pathlib import Path
origin=Path('interrupt.py').read_text()
s=origin.replace("p.keyboard.press('Tab')","p.keyboard.press('Shift+Tab')").replace('if el[0]==\'BODY\' and i>1:break','if el[0]==\'BODY\' and i>1:continue').replace("el[0]=='TEXTAREA'","el[0] in ('INPUT','TEXTAREA') and (el[0]!='INPUT' or el[1]=='message')").replace("r['target'][0]=='TEXTAREA'","r['target'][0] in ('TEXTAREA','INPUT')").replace('for fn in [drag,undo]:','for fn in [drag]:').replace("f.stem+'.'+fn.__name__","f.stem+'.reverse.'+fn.__name__").replace("f.stem+'.'+tag","f.stem+'.reverse.'+tag")
exec(s)
