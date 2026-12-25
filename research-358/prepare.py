from pathlib import Path
base=Path('../research-357')
def get(k):return (base/k).read_text(encoding='utf8')
def put(k,s):Path(k).write_text(s,encoding='utf8')
src=get('build.py').replace('research-354','research-357').replace('ffcaa52f2831e8be131a19fe2180aa016d18d485099b280d7683295658f00ec9','063de08d681eabc92b526d2b42efee2a8d037aca46f708e4d1d2ad68c7dc7bc3').replace('2.17.89','2.17.90').replace('2.17.88','2.17.89').replace("replace('354','357').replace('349','354')","replace('357','358').replace('354','357')")
put('build.py',src)
s=get('rotation.py.txt')
s=s.replace('(?:arms?|vanes?|fins?', '(?:arms?|flaps?|mirrors?|vanes?|fins?').replace('either|both|individual|selected|hinged','either|both|individual|single|selected|hinged')
s=s.replace('(?:tilt|tilting|swivel|pivot|rotate)', '(?:tilt(?:s|ing)?|twist(?:s|ing)?|swivel|pivot|rotate)').replace("explicit=[",r"""explicit=[
  r'(?:allow|let) '+which+leaf+r' (?:to )?(?:pivot|rotate|swivel|tilt|twist) (?:around|about|on) '+mount,
  which+leaf+r' (?:can |should )?(?:pivot|rotate|swivel|tilt|twist) (?:around|about|on) '+mount+r' (?:as|when) (?:i|we|users?) drag',
  r'(?:tilts?|twists?) '+which+leaf+r' along '+mount+r' (?:with (?:a )?drag|by dragging)',
""")
s=s.replace("r'(?:change|set|adjust) the angle of '+which+r'(?:louvers?|louvres?|shutters?|fins?|vanes?)'", "r'(?:chang(?:e|ing)|set(?:ting)?|adjust(?:ing)?) the angle of '+which+leaf")
s=s.replace('(?:no|without|never|disable|cannot|not|avoid|auto|automatically|don.t|prevent)', '(?:no|without|never|disable|cannot|not|avoid|auto|automatically|don.t|prevent|animate|animation of|video of)')
s=s.replace('(?:automatically|as an animation|on a loop|on a schedule|off|','(?:automatically|when the simulation|as an animation|on a loop|on a schedule|off|')
put('rotation.py.txt',s)
put('rotation.tests',get('rotation.tests')+"""
 def test_hardware_and_simulation(self):
  for p in ['allow each flap to rotate about a fixed pin','adjusting the angle of a single vane','twist the fins about their shafts','the user tilts each louvre along its axis with a drag']:
   self.assertTrue(route.angular_edit(p),p)
  for p in ['animate the slats turning about a hinge','video of users tilting each slat around its axle','tilt the view along its axis with a drag','tilt each slat about its axle when the simulation starts']:
   self.assertFalse(route.angular_edit(p),p)
""")

