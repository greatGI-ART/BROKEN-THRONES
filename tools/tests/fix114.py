p='/home/claude/game.html';s=open('/home/claude/game.113.html',encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
# a unit told to hold its fire shoots only at a target the player has given it
R("&&seesUnit(u,u.tgt))?u.tgt:nearestEnemyUnit(u);","&&seesUnit(u,u.tgt))?u.tgt:u.hf?null:nearestEnemyUnit(u);")
R("u.rl=RELOAD[u.wpn]*(u.type==='Archers'?.6:1)*(.9+Math.random()*.2);u.ammo--;}else u.rl=.5;","u.rl=RELOAD[u.wpn]*(u.type==='Archers'?.6:1)*(.9+Math.random()*.2);u.ammo--;}else u.rl=u.hf?.2:.5;")
R('<button id="bRun" class="cmd"></button></div>','<button id="bRun" class="cmd"></button><button id="bFire" class="cmd" style="display:none"></button></div>')
R("setBtn('bRun',IC.run,'Run');","setBtn('bRun',IC.run,'Run');setBtn('bFire',IC.bow,'Auto fire');")
R(" $('bRun').onclick="," $('bFire').onclick=()=>{const L=bowSel();if(!L.length)return;const h=!L.every(u=>u.hf);L.forEach(u=>{u.hf=h;});toast(h?'They hold their fire. Tap an enemy to make them shoot at it.':'They shoot at any enemy in range.');refreshUI();};\n $('bRun').onclick=")
R("function refreshUI(){\n","function bowSel(){return selList().filter(u=>u.rng>0&&u.wpn!=='cat');}\nfunction refreshUI(){\n")
R(" const L=selList();$('bRun').classList"," {const W=bowSel(),h=W.length>0&&W.every(u=>u.hf),k=W.length?(h?'h':'a'):'',B=$('bFire');if(B.dataset.k!==k){B.dataset.k=k;B.style.display=k?'':'none';if(k)setBtn('bFire',IC.bow,h?'Hold fire':'Auto fire');B.classList.toggle('on',h);}}\n const L=selList();$('bRun').classList")
R("u.group,u.ammo,sel.has(u)].join('|')","u.group,u.ammo,u.hf,sel.has(u)].join('|')")
R("(u.rng&&!u.rout?' · '+u.ammo+' shots':'')","(u.rng&&!u.rout?' · '+u.ammo+(u.hf?' held':' shots'):'')")
i=s.index(" ['Battles','Before a battle");j=s.index("'],",i)
s=s[:j]+"<br><br>Archers shoot at any enemy in range. To save their arrows, select them and tap <b>Auto fire</b>: it changes to <b>Hold fire</b>, and they shoot only at an enemy you tap. Tap it again to let them shoot freely."+s[j:]
open(p,'w',encoding='utf-8').write(s)
