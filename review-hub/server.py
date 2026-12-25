"""Local UX Instinct ballot inbox. Only rendered galleries and voting endpoints are served."""
import argparse, datetime, hashlib, html, json, re, sqlite3, sys, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.request import urlopen

HOME=Path(__file__).resolve().parent
ROOT=HOME.parent
PORT=48731
DB=HOME/'private'/'votes.sqlite3'
def connect():
    DB.parent.mkdir(exist_ok=True)
    con=sqlite3.connect(DB,timeout=4)
    con.execute("""CREATE TABLE IF NOT EXISTS ballots (
      gallery TEXT, ballot TEXT, revision INTEGER, submitted TEXT, payload TEXT,
      PRIMARY KEY (gallery,ballot))""")
    return con

def discover(only=None):
    entries={}
    for d in ROOT.glob('research-*'):
        if not re.fullmatch(r'research-\d+',d.name) or d.is_symlink() or d.resolve()!=d:continue
        n=int(d.name[9:])
        if n<38 or (only is not None and n!=only):continue
        for f in d.glob('*.html'):
            if not re.fullmatch(r'[A-Za-z0-9-]+',f.stem) or f.is_symlink() or 'invalid' in f.name.lower():continue
            s=f.read_text(encoding='utf-8-sig',errors='replace')
            if not all(t in s for t in ('const records=[','const ballotKey=',"function vote()", 'design_after_reveal','id="export"', "const pending=")):continue
            records=json.JSONDecoder().raw_decode(s.split('const records=',1)[1])[0]
            if not records or len({r['id'] for r in records})!=len(records):continue
            key=f'{n}/{f.stem}'
            if key in {'307/sample','303/solcheck'}:continue
            # Keep only voting metadata in RAM. Read each self-contained gallery on request.
            records=[{k:r[k] for k in ('id','label','model','taskCheck') if k in r} for r in records]
            entries[key]=(f,records,hashlib.sha256(s.encode()).hexdigest())
    return entries

def choices(rows,records):
    if type(rows)!=list or len(rows)!=len(records):raise ValueError()
    result=[]
    guided=all(r.get('taskCheck')==1 for r in records)
    complete=True
    unlocked=False
    directed=True
    revealed=False
    for row,record in zip(rows,records):
        fields={'side','design','behavior','designSeen','behaviorSeen','seen'}
        if guided:fields.add('task')
        if type(row)!=dict or set(row)!=fields:raise ValueError()
        if row['side'] not in ('A','B') or any(type(row[k])!=bool for k in ['seen','designSeen','behaviorSeen']):raise ValueError()
        item=dict(trial=record['id'],model=record['model'],candidate=row['side'],revealed=row['seen'])
        for k in ['design','behavior']:
            value=row[k]
            if value not in (None,'A','B','Tie'):raise ValueError()
            if row[k+'Seen'] and (not value or not row['seen']):raise ValueError()
            item[k]=value
            item[k+'AfterReveal']=row[k+'Seen']
            item[k+'Winner']=value if value in (None,'Tie') else ('candidate' if value==row['side'] else 'baseline')
        if guided:
            task=row['task']
            if type(task)!=dict or set(task)!={'first','prompted','hint'} or type(task['hint']) is not bool:raise ValueError()
            for phase in ('first','prompted'):
                pair=task[phase]
                if type(pair)!=list or len(pair)!=2 or any(v not in (None,'done','stuck','skip') for v in pair):raise ValueError()
            if not row['design'] and (any(task['first']) or row['behavior']):raise ValueError()
            if not task['hint'] and any(task['prompted']):raise ValueError()
            if not row['behavior'] or not all(task['first']):complete=False
            if row['seen'] or task['hint']:unlocked=True
            if row['designSeen'] or row['behaviorSeen']:raise ValueError()
            if not all(task['prompted']):directed=False
            if row['seen']:revealed=True
            item['task']=task
        if row['design'] or row['behavior']:result.append(item)
    if unlocked and not complete:raise ValueError()
    if revealed and not directed:raise ValueError()
    if not result:raise ValueError()
    return result

def submit(key,body,records,digest):
    ballot=body['ballot']
    if not re.fullmatch('[a-f0-9]{32}',ballot) or type(body['revision'])!=int:raise ValueError()
    if body['digest']!=digest:return 409,{'error':'changed'}
    rows=choices(body['rows'],records)
    payload=json.dumps(dict(digest=digest,votes=rows),ensure_ascii=False)
    now=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    con=connect()
    try:
        with con:
            con.execute('BEGIN IMMEDIATE')
            old=con.execute('SELECT revision,submitted,payload FROM ballots WHERE gallery=? AND ballot=?',(key,ballot)).fetchone()
            if old and old[2]==payload:
                ver,now=old[:2]
            elif (old[0] if old else 0)!=body['revision']:
                return 409,{'error':'stale'}
            else:
                ver=body['revision']+1
                con.execute('INSERT OR REPLACE INTO ballots VALUES (?,?,?,?,?)',(key,ballot,ver,now,payload))
    finally:con.close()
    return 200,dict(submitted=now,revision=ver,count=len(rows))

def index(entries):
    links=[]
    for key in sorted(entries,key=lambda k:(-int(k.split('/')[0]),not k.endswith('/Review'),k)):
        f,records,_=entries[key]
        label=' · '.join(dict.fromkeys(re.split(r'\s*·\s*',r['label'])[0] for r in records))
        links.append(f'<a href="/{key}"><small>Round {key.replace("/", " · ")}</small><strong>{html.escape(label)}</strong><span>{len(records)} pairs &nbsp; →</span></a>')
    return (HOME/'index.html').read_text(encoding='utf8').replace('<!--cards-->',''.join(links))

def review(entry):
    f,_,digest=entry
    page=f.read_text(encoding='utf-8-sig',errors='replace')
    if hashlib.sha256(page.encode()).hexdigest()!=digest:raise ValueError()
    js=(HOME/'submit.js').read_text(encoding='utf8').replace('__DIGEST__',digest)
    if entry[1] and all(r.get('taskCheck')==1 for r in entry[1]):
        js='const captureTasks=true;'+js.replace('seen:!!v.seen}));','seen:!!v.seen,task:taskAnswers(v)}));').replace('JSON.stringify(list.map(({seen,...r})=>r))','JSON.stringify(list)')
    return page.rsplit('</script>',1)[0]+'\n'+js+'\n</script></html>'

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def send(self,status,body,kind='application/json'):
        raw=(body if isinstance(body,str) else json.dumps(body)).encode()
        self.send_response(status)
        for k,v in {'Content-Type':kind+'; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff','X-Frame-Options':'DENY','Referrer-Policy':'no-referrer','Content-Length':str(len(raw))}.items():self.send_header(k,v)
        self.end_headers()
        self.wfile.write(raw)
    def do_GET(self):
        if self.headers.get('Host')!=self.server.host:return self.send(403,{})
        if self.path=='/health':return self.send(200,{'app':'ux-review-hub','version':3})
        if self.path=='/':
            known={int(k.split('/')[0]) for k in self.server.entries}
            for d in ROOT.glob('research-*'):
                if re.fullmatch(r'research-\d+',d.name) and int(d.name[9:])>max(known,default=37):
                    self.server.entries.update(discover(int(d.name[9:])))
            return self.send(200,index(self.server.entries.copy()),'text/html')
        match=re.fullmatch(r'/(\d{2,5})/[a-zA-Z0-9-]+',self.path)
        if match and self.path[1:] not in self.server.entries:
            self.server.entries.update(discover(int(match[1])))
        item=self.server.entries.get(self.path[1:])
        if item and self.path.startswith('/'):
            try:return self.send(200,review(item),'text/html')
            except (OSError,ValueError):return self.send(409,'Gallery changed. Restart the review hub.','text/plain')
        self.send(404,{})
    def do_POST(self):
        self.connection.settimeout(6)
        if self.headers.get('Host')!=self.server.host or self.headers.get('Origin')!='http://'+self.server.host or self.headers.get('Content-Type')!='application/json':return self.send(403,{})
        key=self.path.removeprefix('/submit/')
        if not self.path.startswith('/submit/') or key not in self.server.entries:return self.send(404,{})
        try:
            length=int(self.headers.get('Content-Length','0'))
            if not 0<length<=65536:raise ValueError()
            body=json.loads(self.rfile.read(length))
            _,records,digest=self.server.entries[key]
            status,result=submit(key,body,records,digest)
        except (ValueError,TypeError,KeyError,IndexError):return self.send(400,{})
        except (OSError,sqlite3.Error):return self.send(503,{})
        self.send(status,result)

def serve(port,launch=False):
    host=f'127.0.0.1:{port}'
    url='http://'+host
    if launch:
        try:
            with urlopen(url+'/health',timeout=1) as reply:
                if json.load(reply).get('app')=='ux-review-hub':
                    webbrowser.open(url)
                    return
        except (OSError,ValueError):pass
    entries=discover()
    with ThreadingHTTPServer(('127.0.0.1',port),Handler) as server:
        server.host=host
        server.entries=entries
        if launch:webbrowser.open(url)
        server.serve_forever()

if __name__=='__main__':
    args=argparse.ArgumentParser()
    args.add_argument('--open',action='store_true')
    args.add_argument('--results',action='store_true')
    args.add_argument('--test',action='store_true')
    opts=args.parse_args()
    if opts.test:DB=HOME/'private'/'qa.sqlite3'
    if opts.results:
        if not DB.exists():print('No submissions yet.');sys.exit()
        for key,ballot,revision,date,payload in connect().execute('SELECT * FROM ballots ORDER BY submitted DESC'):
            print(json.dumps(dict(gallery=key,revision=revision,submitted=date,**json.loads(payload)),ensure_ascii=True))
    else:serve(PORT+int(opts.test),opts.open)

