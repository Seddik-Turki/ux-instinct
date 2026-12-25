from restart import trial
from compose import test
from reconnect import runchat
from probe import *
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 n=sys.argv[1]
 for m in ['queued','connected']:test(b,n,m)
 trial(b,out/(n+'.html'))
 runchat(b,n)
