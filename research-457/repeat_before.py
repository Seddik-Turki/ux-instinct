import repeat_probe as rp
import local_reset as local
with rp.browser() as b:
 for i in [1,2]:
  for f in (rp.prepare('fresh'),local.build()):rp.run(b,f,'repeat',i)
