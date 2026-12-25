from check import *
import enter_test,tab_evidence,wheel_score,write_score,actions462
parts=[wheel_score,actions462,tab_evidence,enter_test,write_score]
def options():return ''.join(m.options() for m in parts)
def pair(f,broken):
 if broken:
  assert matches(f)['output']
  img=root/'survey'/(f.stem+'.1280.jpg')
  assert read(img.with_suffix('').with_suffix('.json'))['1280']['image']==sha(img.read_bytes())
  return {k:(img if i==0 else None,'Unavailable · App failed to start') for i,k in enumerate(re.findall(r'<option value="([^"]+)"',options()))}
 return {k:v for m in parts for k,v in m.pair(f,False).items()}



