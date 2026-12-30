s=open('/home/claude/game.131.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
R("{id:'widowbran',img:'dl_widow',when:()=>CS.part!==2&&CS.bros.bran==='free'&&CS.turn>=5&&","{id:'widowbran',img:'dl_widow',pri:1,when:()=>CS.part!==2&&CS.bros.bran==='free'&&CS.turn>=4&&")
# what follows from the player's own word comes as soon as it is due
for k in ("{id:'isoldesons',img:'dl_widow',","{id:'rooklord',img:'bd_turncoat',"):R(k,k+"pri:1,")
i=s.index("{id:'osrictalks',");j=s.index("when:",i);s=s[:j]+"pri:1,"+s[j:]
# Osric beaten a second time, after a pardon or from exile: he is brought before Caelan again
R(" const conq=NATIONS.filter(k=>P.gone[k]==='conq').length;\n if(!P.coal&&!P.orm&&conq>=2"," await osricAgain();\n const conq=NATIONS.filter(k=>P.gone[k]==='conq').length;\n if(!P.coal&&!P.orm&&conq>=2")
R("async function holmRise(){",r"""async function osricAgain(){const P=CS.p2,f=CS.fate&&CS.fate.osric;if(P.osr2||CS.bros.osric!=='captured'||!(P.osrT||(P.holmR||P.coal)&&f==='pardon'||P.holm&&P.holm.o==='osric'))return;P.osr2=1;cSave();
 const ex=f==='exile',ma=CS.sevC&&CS.sevC.mother==='a';
 await p2Scene([{img:'chains',fx:['dust'],cam:[.5,.5,1.04,.46,.42,1.2],t:'Osric, once more',x:'For the second time in your life, your brother Osric is brought before you in chains. '+(ex?'You sent him away with his life, and he came back with an army.':'You let him walk free from your hall, and he came back with an army.')+'\n\n“You gave me my life,” he says. “You never gave me anything to do with it. They came to me with a crown, Caelan. What would you have done?”'+(ma?'\n\nYou think of a letter in your mother’s hand.':''),bg:'dirt',tint:'rgba(20,8,0,.4)'}]);
 const v=await cDlg('The fate of Osric','Lord Thorne speaks before anyone else can. “You were merciful once, my king, and men died for it. The whole court is watching what you do now.”',[['Execute him','execute'],['Head on a pike','pike'],['Lock him in the tower for life','tower','pri'],['Pardon him again','pardon']]);
 const dead=v==='execute'||v==='pike';CS.fate.osric=v==='pike'?'execute':v;if(dead)CS.bros.osric='dead';P.osrF=v;
 const mum=ma?(dead?'\n\nYour mother sends no letter this time. She never writes to you again.':'\n\nA letter comes from your mother. It has only two words in it: “Thank you.”'):'';if(ma&&dead)addH(-5);
 if(v==='pike'){deed(-12,18);await noted('pike','Osric’s head rises above the gate of Aurenhall, where he was once crowned. Nobody calls it cruel out loud.'+mum);}
 else if(v==='execute'){deed(-5,10);await noted('chains','Osric dies at dawn. He asks for no priest and no blindfold. Even the men who fought for him say that he had his chance.'+mum);}
 else if(v==='tower'){deed(5,2);await noted('chains','Osric goes up the stairs of the north tower, and the door is locked behind him. He has a window, a fire and his books. He will never lead another army.'+mum);}
 else{deed(10,-10);await noted('pardon_o','You strike off his chains a second time. Osric looks at you as if he cannot understand it. Lord Thorne turns his face away. Some call you a saint, and some call you a fool.'+mum);}
 cSave();cPanel();}
async function holmRise(){""")
R("function broTake(o){if(fsHold(o))return;if(o==='osric'){CS.bros.osric='captured';","function broTake(o){if(fsHold(o))return;if(o==='osric'){CS.bros.osric='captured';if(CS.part===2&&CS.p2)CS.p2.osrT=1;")
R("put to death by his brother',","put to death by his brother',tower:'locked in the north tower for life',")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
