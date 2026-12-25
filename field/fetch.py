from pathlib import Path
from urllib.request import urlopen
from hashlib import sha256
pins={'frontend':'anthropics/skills/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md','vercel':'vercel-labs/web-interface-guidelines/434b7f91364665f2f733b310ec54809bf8f37937/command.md'}
if __name__=='__main__':
 Path('hosts').mkdir(exist_ok=True)
 for name,url in pins.items():
  content=urlopen('https://raw.githubusercontent.com/'+url,timeout=35).read()
  print(name,len(content),sha256(content).hexdigest())
  (Path('hosts')/(name+'.md')).write_bytes(content)

if __name__=='__main__':
 font=urlopen(Path('font.url').read_text().strip(),timeout=30).read()
 assert font[:4]==b'wOF2'
 Path('hosts/inter.woff2').write_bytes(font)
