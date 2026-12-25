from evidence import *
def needs(n):
 rows=[inspect_case(n,m)[1] for m in modes]
 return n=='repair' or any(row['sent'] and not row['full'] for row in rows) or rows[0]['sent']!=rows[1]['sent']
if __name__=='__main__':
 with browser() as b:
  for n in sys.argv[1:] or [*cfg,'repair']:
   if needs(n):
    for m in modes:run_case(b,n,m,2)
