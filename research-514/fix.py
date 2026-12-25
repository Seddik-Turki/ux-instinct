css={
'show1-astra':'.viewport{height:244px}.fold-controls{padding-block:10px}.fold-title{margin-bottom:3px}.hint{display:none}',
'show1-sol':'.scene{height:203px;min-height:0}.folds{padding-block:9px}.stage-foot{padding-block:3px}.panel-head{margin-bottom:4px}',
'show2-astra':'.studio{height:354px;min-height:0}#scene{inset:50px 0 103px}.controls-wrap{bottom:7px}.controls{padding:8px 0}.hint{margin-top:5px}',
'show2-sol':'.stage{height:235px;min-height:0}#lp-scene{height:calc(100% - 26px)}.controls{padding-block:6px}'
}
def patch(n,s):
 rules=css[n.removesuffix('-prior')]
 cond='(min-width:560px) and (max-width:820px) and (min-height:340px) and (max-height:440px)'
 script="""<script>
 (()=>{
 let keyboard=false;
 document.addEventListener('keydown',e=>{keyboard=e.key==='Tab'},true);
 document.addEventListener('pointerdown',()=>{keyboard=false},true);
 document.addEventListener('focusin',e=>{
 if(!keyboard||!e.target.matches('input[type=range]')||!matchMedia('COND').matches)return;
 const el=e.target;
 requestAnimationFrame(()=>{
 if(document.activeElement!==el)return;
 const b=el.getBoundingClientRect();
 window.scrollBy({top:Math.round(b.bottom-innerHeight+35),behavior:'instant'});
 });
 });
 })();
 </script>""".replace('COND',cond)
 return s.replace('</style>','@media '+cond+'{'+rules+'}</style>',1).replace('</head>',script+'</head>',1)

