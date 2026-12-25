one="""@media(max-width:740px) and (max-height:536px){
.chat{height:calc(100dvh - 87px)}
.chat-header{padding-block:6px}
.chat-header p{display:none}
.composer-inner{padding-block:5px}
textarea{max-height:clamp(57px,19dvh,88px);overflow-y:auto}
}"""
two="""@media(max-width:810px) and (max-height:590px){
.chat{height:calc(100dvh - 71px)}
.room-header{padding-block:7px}
.room-header p{display:none}
.composer{padding-block:5px}
textarea{max-height:clamp(58px,19dvh,88px);overflow-y:auto}
}
@media(max-width:540px) and (max-height:570px){
.chat{height:calc(100dvh - 110px)}
}"""
def patch(n,s):
 css=one if n.startswith('show1') else two
 assert s.count('</style>')==1
 return s.replace('</style>',css+'</style>')
