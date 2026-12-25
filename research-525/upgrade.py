from pathlib import Path
import hashlib
hub=Path('../review-hub')
def load(name,h):
 p=Path('server.v2')
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h
 return p.read_text(encoding='utf8')
s=load('server.py','05f025f3b767b1f7fa6cdc20a29566063b6a4c9982fda709e51251592af06e37')
s=s.replace('    result=[]\n    for row,record in zip(rows,records):','''    result=[]
    guided=all(r.get('taskCheck')==1 for r in records)
    complete=True
    unlocked=False
    for row,record in zip(rows,records):''')
s=s.replace("if type(row)!=dict or set(row)!={'side','design','behavior','designSeen','behaviorSeen','seen'}:raise ValueError()", """fields={'side','design','behavior','designSeen','behaviorSeen','seen'}
        if guided:fields.add('task')
        if type(row)!=dict or set(row)!=fields:raise ValueError()""")
s=s.replace("        if row['design'] or row['behavior']:result.append(item)", """        if guided:
            task=row['task']
            if type(task)!=dict or set(task)!={'first','prompted','hint'} or type(task['hint']) is not bool:raise ValueError()
            for phase in ('first','prompted'):
                pair=task[phase]
                if type(pair)!=list or len(pair)!=2 or any(v not in (None,'done','stuck','skip') for v in pair):raise ValueError()
            if not row['design'] and (any(task['first']) or row['behavior']):raise ValueError()
            if not task['hint'] and any(task['prompted']):raise ValueError()
            if not row['behavior'] or not all(task['first']):complete=False
            if row['seen'] or task['hint']:unlocked=True
            if row['seen'] and not all(task['prompted']):raise ValueError()
            item['task']=task
        if row['design'] or row['behavior']:result.append(item)
    if unlocked and not complete:raise ValueError()""")
s=s.replace("if row['seen'] or task['hint']:unlocked=True","if row['seen'] or task['hint']:unlocked=True\n            if row['designSeen'] or row['behaviorSeen']:raise ValueError()")
s=s.replace("if row['seen'] and not all(task['prompted']):raise ValueError()", "if not all(task['prompted']):directed=False\n            if row['seen']:revealed=True")
s=s.replace("    unlocked=False","    unlocked=False\n    directed=True\n    revealed=False")
s=s.replace("    if unlocked and not complete:raise ValueError()","    if unlocked and not complete:raise ValueError()\n    if revealed and not directed:raise ValueError()")
s=s.replace("if not result:raise ValueError()", "if not result:raise ValueError()")
s=s.replace("js=(HOME/'submit.js').read_text(encoding='utf8').replace('__DIGEST__',digest)", """js=(HOME/'submit.js').read_text(encoding='utf8').replace('__DIGEST__',digest)
    if entry[1] and all(r.get('taskCheck')==1 for r in entry[1]):
        js='const captureTasks=true;'+js.replace('seen:!!v.seen}));','seen:!!v.seen,task:taskAnswers(v)}));').replace('JSON.stringify(list.map(({seen,...r})=>r))','JSON.stringify(list)')""")
s=s.replace("{'app':'ux-review-hub','version':2}","{'app':'ux-review-hub','version':3}")
assert s.count('if guided:')==2
s=s.replace("            entries[key]=(f,records,", """            # Keep only voting metadata in RAM. Read each self-contained gallery on request.
            records=[{k:r[k] for k in ('id','label','model','taskCheck') if k in r} for r in records]
            entries[key]=(f,records,""")
Path('server.next').write_text(s,encoding='utf8')
compile(s,'server.next','exec')



