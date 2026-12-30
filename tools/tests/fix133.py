s=open('/home/claude/game.132.html',encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# Bran is the first brother beaten, so his wife must come at once, and her sons are settled even if she never came
R("CS.part!==2&&CS.bros.bran==='free'&&CS.turn>=4&&CS.armies","CS.part!==2&&CS.bros.bran==='free'&&CS.turn>=2&&CS.armies")
R("CS.bros[o]='dead';CS.armies=CS.armies.filter(a=>a.o!==o);(CS.fallQ","CS.bros[o]='dead';if(o==='bran'&&CS.part!==2)CS.branT=CS.turn;CS.armies=CS.armies.filter(a=>a.o!==o);(CS.fallQ")
R(" {id:'rooklord',",""" {id:'isoldelate',img:'dl_widow',pri:1,when:()=>CS.branT&&!CS.isolde&&!CS.branSons&&CS.bros.bran==='dead',
  t:'Bran’s sons',x:()=>(CS.sevC&&CS.sevC.widowbran?'Bran is dead. Lady Isolde is brought before you again, with her two boys, nine and eleven. You made her no promise.':'Bran is dead. His wife, Lady Isolde, is brought before you with her two boys, nine and eleven.')+'\\n\\n“They are your brother’s blood,” she says. “They are children. Let them live.”\\n\\nYour lords wait until she has finished. “They will grow up, my lord. One day someone will raise an army in their name. End it now, and spare Arden another war.”',
  o:()=>[['Let them live (+Honour; the boys may return one day)','a','pri'],['Have them quietly killed (+Dread, −Honour)','b']],
  r:{a:()=>{addH(5);CS.branSons='spared';return 'You send Isolde and the boys to her family across the mountains. Two of your lords leave court in disgust. At the gate she looks back once. “I will not forget,” she says. You are not sure which way she means it.';},
   b:()=>{addD(6);addH(-8);CS.branSons='killed';return 'It is done quietly, in the night. Isolde is found in the chapel in the morning, and she does not speak again. Nobody at court says a word about it, and everybody knows.';}}},
 {id:'rooklord',""")
R("'He kept his oath and spared Bran’s sons.':'He broke his oath and had Bran’s sons killed.'","(CS.isolde?'He kept his oath and spared Bran’s sons.':'He spared Bran’s sons.'):(CS.isolde?'He broke his oath and had Bran’s sons killed.':'He had Bran’s sons killed.')")
open('/home/claude/game.html','w',encoding='utf-8').write(s)
