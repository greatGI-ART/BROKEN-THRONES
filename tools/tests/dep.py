from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    errs=[];b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':900,'height':412});pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500);pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500)
    for sg in (False,True):
        pg.evaluate("""(sg=>{cDlg=async(t,h,b)=>b[0][1];['scene','cdlg','title'].forEach(i=>$(i).style.display='none');const a=CS.armies.find(z=>z.o==='caelan'),f=CS.armies.find(z=>z.o!=='caelan');window.DONE=0;if(sg)CS.prov.aurenhall='caelan';cBattle0(sg?f:a,sg?a:f,sg?'aurenhall':f.prov,false,!sg,[]).then(()=>DONE=1);})(%s);0"""%('true' if sg else 'false'));pg.wait_for_timeout(1500);pg.evaluate("for(let i=0;i<12;i++)if($('scene').style.display!=='none'&&$('sskip'))$('sskip').click();0");pg.wait_for_timeout(4000)
        x=pg.evaluate("[MODE,DEPLOY,getComputedStyle($('dep')).display]");pg.evaluate("openBMenu();$('bmRetreat').click();0");pg.wait_for_timeout(300);y=pg.evaluate("getComputedStyle($('dep')).display");pg.wait_for_timeout(4500)
        print(pg.evaluate("[!!CB,started,over,$('cdlg').style.display,$('scene').style.display,$('load').style.display,$('stitle')&&$('stitle').textContent]"),x,'just after retreat',y,'on the map',pg.evaluate("[getComputedStyle($('camp')).display,getComputedStyle($('dep')).display,DEPLOY,AIHOLD]"));pg.screenshot(path='sgx/dep%d.png'%sg);pg.evaluate("$('cdlg').style.display='none';0")
    print(errs);b.close()
