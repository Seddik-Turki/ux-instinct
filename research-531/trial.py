from probe import *
def patches(k):
 rules={
 'sol-1-control':'.workspace{min-height:0} .room-header,.compose{padding-block:3px;min-height:0}.compose-box{display:flex;align-items:flex-end}.compose-box textarea{height:98px!important;min-width:0;flex:1}.compose-actions{flex:none}.thread{padding-block:0}',
 'sol-1-skill':'.room-header{grid-row:1}.pin-bar{grid-row:2}.thread{grid-row:3}.dock{grid-row:4}.dock-inner{padding-block:1px}.composer{display:flex;align-items:end}.composer-actions{flex:none}.composer textarea{min-width:0;flex:1;height:93px!important}',
 'sol-2-control':'.layout{min-height:0;height:auto}.chat{height:calc(100dvh - 68px)}.room-header,.composer-area{padding-block:3px;min-height:0}.composer{display:flex;align-items:end}.compose-tools{flex:none}.composer textarea{height:97px!important;min-width:0;flex:1}.thread{padding-block:0}',
 'astra-1-control':'.composer-area,.messages,.roomhead{padding-block:2px;min-height:0}.composer{display:flex;align-items:end}.composer-tools{flex:none}.composer textarea{min-width:0;flex:1;padding-block:3px;height:94px!important}.pinbar{padding-block:2px}',
 'astra-2-control':'.composerarea,.feed{padding-block:2px}.composer{display:flex;align-items:end}.composerbar{flex:none}.composer textarea{flex:1;min-width:0;padding-block:3px;height:100px!important}.app{grid-template-rows:58px minmax(0,1fr)}',
 'astra-1-skill':'.composer textarea{max-height:102px!important;height:100px!important}'
 }
 return '@media(min-width:640px) and (max-height:450px){'+rules.get(k,'')+'}'
def trial(b):
 for k,p in each(b):
  if '2-skill' in k:continue
  p.add_style_tag(content=patches(k))
  rotate(p)
  p.screenshot(path=k+'.jpg',quality=90)
  print(k,field(p).bounding_box(),button(p).bounding_box(),flush=True)
if __name__=='__main__':
 with browser() as b:trial(b)
