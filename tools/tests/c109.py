from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.wait_for_timeout(500)
    pg.evaluate("$('camp').style.display='block';cResize();cPanel();window.LOG=[];window.ANS='no';cDlg=async(t,h,bt)=>{LOG.push(t);const k=bt.map(x=>x[1]);return k.includes(ANS)?ANS:k[k.length-1];};0")
    r=pg.evaluate("""(async()=>{const o=[];CS.part=1;CS.p2=null;const city='aurenhall',N=[...CADJ[PI[city]]].map(j=>PROV[j].id);CS.prov[city]='caelan';const e=N[0],f=N[1];CS.prov[e]='bran';CS.prov[f]='caelan';
      CS.armies=[{id:901,o:'caelan',prov:city,name:"My army",u:[U('Swordsmen'),U('Spearmen')]},{id:902,o:'bran',prov:e,name:"Bran host",u:[U('Swordsmen'),U('Spearmen'),U('Spearmen')]},{id:903,o:'caelan',prov:f,name:'Relief',u:[U('Archers')]}];const a=CS.armies[0],B=CS.armies[1],C=CS.armies[2];
      CS.sg={};o.push('free: '+hTargets(a).length+' ways');CS.sg={[city]:{a:902,h:0}};o.push('shut in: '+hTargets(a).map(q=>q.p.id+'/'+q.t)+' besieger at '+e);
      await cMove(a,f);o.push('tried to leave: still at '+a.prov+' ['+LOG.join('; ')+']');LOG.length=0;await cMergeAsk(a,C);o.push('merge out: '+a.prov+' '+LOG.join('; '));LOG.length=0;
      ANS='m';await cMergeAsk(C,a);o.push('merge in: C at '+C.prov+' units '+a.u.length);ANS='no';LOG.length=0;await cMove(C,city);o.push('march in: '+C.prov);
      o.push('help elsewhere '+cNearby(f,C,'bran').length+', against besieger '+cNearby(e,C,'bran').map(z=>z.name));
      const oB=cBattle;let bt=null;cBattle=async(x,y,p)=>{bt=[x.name,y.name,p];return true;};ANS='go';const od=cDlg;let n=0;cDlg=async(t,h,b2)=>{LOG.push(t);return b2.some(q=>q[1]==='go')?'go':b2.some(q=>q[1]==='auto')?'auto':'ok';};await cMove(a,f);o.push('break out battle: '+bt);cDlg=od;
      // enemy shut in stays
      CS.prov[e]='bran';CS.sg={};const wall='aurenhall';CS.prov[wall]='bran';B.prov=wall;a.prov=e;CS.prov[e]='caelan';a.u=Array.from({length:8},()=>U('Swordsmen'));CS.sg={[wall]:{a:901,h:0}};for(let i=0;i<12;i++)await cAI(B);o.push('enemy shut in after 12 turns at '+B.prov);
      // Maskhold food
      const M=PROV.find(p=>p.id==='maskhold');o.push('Maskhold food '+sgLeft('maskhold')+' seasons, guard '+(sgDef('maskhold')?1:0));CS.armies.push({id:905,o:CS.prov.maskhold,prov:'maskhold',name:'g',u:Array.from({length:10},()=>U('Heavy cavalry'))});o.push('with ten units '+sgLeft('maskhold'));cityGr('maskhold');CS.sg.maskhold={a:901,h:0};CS.gran.maskhold-=3*sgNeed(sgDef('maskhold'));o.push('after 3 seasons '+sgLeft('maskhold'));cBattle=oB;return o;})()""")
    print('\n'.join(r))
    # start battle bar
    start_js="""(()=>{const u=l=>l.map(t=>U(t));const A=u(['Swordsmen']),B=u(['Spearmen']);CB={mine:{u:A},foe:{u:B},pid:'aurenhall',done:()=>{}};launchBattle({land:'arden_fields',map:'arden_fields',siege:false,A,B,enemy:'Bran',winter:false,wx:'clear'});})();0"""
    for how in ('retreat','title'):
        pg.evaluate(start_js);pg.wait_for_timeout(2500);a=pg.evaluate("[DEPLOY,getComputedStyle($('dep')).display]")
        pg.evaluate("window.endGame0=0;0");pg.evaluate("CB={mine:{u:[]},foe:{u:[],o:'bran'},done:()=>{}};over=true;"+("(0,eval)('1');" ))
        if how=='title':pg.evaluate("toTitle();0")
        else:pg.evaluate("REALEND&&0;0") if pg.evaluate("typeof REALEND!=='undefined'") else pg.evaluate("$('bmRetreat')&&0;0")
        print(how,a,pg.evaluate("[DEPLOY,getComputedStyle($('dep')).display]"))
    print(errs);b.close()
