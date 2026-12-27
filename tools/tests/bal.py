from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.evaluate(BOT);pg.evaluate("LADDERS=true;0")
    D=["General's guard",'Archers','Archers','Spearmen','Swordsmen','Spearmen','Crossbowmen','Heavy cavalry'];A=["General's guard",'Swordsmen','Spearmen','Pikemen','Axemen','Swordsmen','Archers','Crossbowmen','Heavy cavalry','Light cavalry']
    for c in sys.argv[1].split(','):
        for d in (True,False):
            o=[]
            for k in range(5):
                start(pg,c,D if d else A,A if d else D,d,0);r=pg.evaluate("simrun(600,%s)"%('false' if d else 'true'));o.append(pg.evaluate("cnt()")+('W' if (pg.evaluate("ENDS") or [0])[0] else 'L' if pg.evaluate("ENDS") else '-')+str(r[0]))
            print(c,'idle defence' if d else 'attack',o,flush=True)
    b.close()
