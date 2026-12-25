def chat_direction(msg,ids):
 if not set(ids)&{'chat','outbox'}:return False
 text=' '.join(msg.lower().split())
 lang=r'\b(?:arabic|hebrew|urdu|farsi|persian|pashto|rtl|right[ -]to[ -]left|mixed[ -]direction|bidirectional text)\b'
 if not re.search(lang,text):return False
 if re.search(r"\b(?:no|not|without|never|avoid|omit|exclude|disable|don.t|skip)\b[^.,;!?]{0,32}"+lang,text):return False
 if re.search(lang+r' (?:later|out of scope|not supported|is excluded|numerals?|digits?|numbers?|rugs?|carpets?|coffee|cats?|food|cuisine|restaurants?|calligraphy)\b|\b(?:ios|swiftui|android|kotlin|flutter|react native|native app|rtl simulation)\b',text):return False
 return True

def guidance(msg,inline=False,script=None):
 base=_guidance(msg,inline,script)
 if not inline or not base or not chat_direction(msg,plan(msg)[0]):return base
 note=' Use dir=auto on the composer and each message body. Apply CSS unicode-bidi:plaintext per paragraph. Check RTL then LTR punctuation across Send.'
 if len(base+note)<=LIMIT:return base+note
 short=' Chat input and bodies: dir=auto, unicode-bidi:plaintext.'
 for a,b in [('For prose and chat, isolate native history for these two only. Both get one titled srcdoc iframe each per project.', 'Isolate prose and chat only, one titled srcdoc iframe each per project.'),
             ('For new UI, finish the visual draft and main flow first. Then test UX.', 'Draft new UI and main flow before UX checks.'),
             ('For new UI, implement the visual draft and primary flow first. For existing UI, start from the current design.', 'Preserve design. Draft new UI and main flow first.'),
             ('Keep the focal point, hierarchy and usable alternatives intact.', 'Keep hierarchy and alternatives.'),
             ('Then, before finishing, apply this when relevant. ', 'Then check UX. ')]:
  if len(base+short)<=LIMIT:break
  base=base.replace(a,b)
 return base+short if len(base+short)<=LIMIT else base

