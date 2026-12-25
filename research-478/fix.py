from diagnose import *
s=get(f)
grip=[297,499,22,0]
def repaired(text):
 a='context.setTransform(canvas.width / v.width, 0, 0, canvas.height / v.height, 0, 0);'
 assert text.count(a)==1
 return text.replace(a,a.replace('canvas.','context.canvas.'))
def shader(text):
 a='precision mediump float;'
 assert text.count(a)==1
 return text.replace(a,'precision highp float;')
if __name__=='__main__':
 with browser() as b:
  inspect(b,'offset',s,grip)
  inspect(b,'fallback',repaired(s),grip)
  inspect(b,'both',shader(repaired(s)),grip)
