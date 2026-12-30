s=open('/home/claude/game.133.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# the woman with the key is Varen's secret mistress now, not Bran's wife. isoldesons stays only for wars where Bran's wife was already sworn to
cut(" {id:'widowbran',"," {id:'isoldesons',",""" {id:'varenwoman',img:'dl_widow',pri:1,when:()=>CS.part!==2&&CS.bros.varen==='free'&&CS.turn>=4&&!(CS.sev&&CS.sev.widowbran)&&(CS.turn>=6||CS.armies.some(a=>a.o==='caelan'&&[...CADJ[PI[a.prov]]].some(j=>CS.prov[PROV[j].id]==='varen'))),
  t:'Varen’s secret',x:()=>'A cloaked woman is brought to you at night. Her name is Isolde, and nobody at your table has ever heard it.\\n\\n“Varen tells the world that God called him out of the cloister, and that he has never touched a woman. I have been his mistress for ten years. We have two sons.” She lays a key on the table. “He will die in this war. When he does, your lords will want my boys dead too. This opens the postern gate of his hall. Swear that they will live, and it is yours.”',
  o:()=>[['Swear it (+Honour, Varen’s hall is weakened)','a','pri'],['Refuse her (+Dread)','b']],
  r:{a:()=>{promise('isolde','vsons');addH(3);CS.vw=1;const p=PROV.find(q=>q.seat==='varen');if(p)(CS.gran=CS.gran||{})[p.id]=0;return 'You give your word. Isolde leaves the key on the table. Varen’s hall will not hold out long now. Your chaplain crosses himself. Lord Harlan only laughs, and says that God must have a sense of humour after all.';},
   b:()=>{addD(3);return '“I make no promises to my brother’s mistress.” She looks at you for a long moment. “He prays for you, you know. Every night. I will tell him to stop.”';}}},
 {id:'varensons',img:'dl_widow',pri:1,when:()=>CS.vw&&CS.bros.varen==='dead'&&promised('isolde','vsons'),
  t:'Varen’s sons',x:()=>'Varen is dead. His two boys, seven and nine, are in your keeping. Until this week, nobody in Arden knew they had been born.\\n\\nYour lords come to you together. “Bastards or not, they are Halvard’s grandsons, my lord. One day some priest will put a crown on one of them and call it God’s will. End it now, and spare Arden another war.”',
  o:()=>[['Keep your word (+Honour; the boys may return one day)','a','pri'],['Have them quietly killed (break your oath)','b']],
  r:{a:()=>{keepPromise('isolde','vsons');addH(5);CS.varenSons='spared';return 'You send Isolde and the boys across the mountains, under another name. Two of your lords leave court in disgust. She writes to you once, a single line: “I will not forget.” You are not sure which way she means it.';},
   b:()=>{breakPromise('isolde','vsons');addD(6);CS.varenSons='killed';return 'It is done quietly, in the night. By midsummer every court on the mainland knows that your oath is worth nothing.';}}},
 {id:'varenlate',img:'dl_widow',pri:1,when:()=>(CS.part!==2||CS.varenT)&&!CS.vw&&!CS.varenSons&&CS.bros.varen==='dead'&&!(CS.sev&&CS.sev.widowbran),
  t:'Varen’s sons',x:()=>(CS.sevC&&CS.sevC.varenwoman?'Varen is dead. Isolde is brought before you again, and this time her two boys are with her, seven and nine. You made her no promise.':'Varen is dead. Among the people taken from his hall is a woman named Isolde, with two boys, seven and nine. Varen told the world that he had never touched a woman. She was his mistress for ten years, and the boys are his.')+'\\n\\n“They are your father’s grandsons,” she says. “They are children. Let them live.”\\n\\nYour lords wait until she has finished. “One day some priest will put a crown on one of them and call it God’s will, my lord. End it now, and spare Arden another war.”',
  o:()=>[['Let them live (+Honour; the boys may return one day)','a','pri'],['Have them quietly killed (+Dread, −Honour)','b']],
  r:{a:()=>{addH(5);CS.varenSons='spared';return 'You send Isolde and the boys across the mountains, under another name. Two of your lords leave court in disgust. At the gate she looks back once. “I will not forget,” she says. You are not sure which way she means it.';},
   b:()=>{addD(6);addH(-8);CS.varenSons='killed';return 'It is done quietly, in the night. Isolde is found in the chapel in the morning, and she does not speak again. Nobody at court says a word about it, and everybody knows.';}}},
""")
cut(" {id:'isoldelate',"," {id:'rooklord',","")
R("if(o==='bran'&&CS.part!==2)CS.branT=CS.turn;","")
# however he died, and even if he was the last to fall just before the coronation
R("async function cActEnd(){","async function cActEnd(){if(CS.bros.varen==='dead')CS.varenT=CS.turn;")
R(" if(CS.branSons)L.push("," if(CS.varenSons)L.push(CS.varenSons==='spared'?(CS.vw?'He kept his oath and spared Varen’s secret sons.':'He spared Varen’s secret sons.'):(CS.vw?'He broke his oath and had Varen’s secret sons killed.':'He had Varen’s secret sons killed.'));\n if(CS.branSons)L.push(")
R("branSons:CS.branSons||null,","branSons:CS.branSons||null,varenSons:CS.varenSons||null,")
R("'widowbran','eve'","'varenwoman','eve'");R("const KBSTAY=['massacre','widow','isoldesons'","const KBSTAY=['massacre','widow','isoldesons','varensons'")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
