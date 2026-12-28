from sgsim import *
g=sys.argv[1]
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.evaluate(BOT);pg.evaluate("LADDERS=true;UT.Archers[9]=%s;0"%g)
    D=["General's guard",'Archers','Archers','Spearmen','Swordsmen','Spearmen','Crossbowmen','Heavy cavalry'];A=["General's guard",'Swordsmen','Spearmen','Pikemen','Axemen','Swordsmen','Archers','Crossbowmen','Heavy cavalry','Light cavalry']
    w=[0,0,0];m=f=0
    for k in range(18):
        start(pg,'aurenhall',A,D,False,0);r=pg.evaluate("simrun(600,true)");e=pg.evaluate("ENDS");w[2 if not e else 0 if e[0] else 1]+=1;a,c=[int(x) for x in pg.evaluate("cnt()").split(' v ')];m+=a;f+=c
        print(g,k+1,'win/lose/draw',w,'men left mine',round(m/(k+1)),'foe',round(f/(k+1)),flush=True)
    b.close()
