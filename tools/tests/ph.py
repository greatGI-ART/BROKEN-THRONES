from inv0 import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.evaluate(BOT);pg.evaluate(INV);pg.evaluate("LADDERS=true;0")
    for c in ['aurenhall','aldmoor']:
        for ph in (1,2,3):
            start(pg,c,AT,DF,False,ph);pg.evaluate("BAD={};EX=[];seed(4);inv()")
            r=pg.evaluate("""(()=>{while(time<600&&!over){const t1=time+1;while(time<t1&&!over)step(.05);inv();bot();}return [time|0,over];})()""");print(c,'phase',ph,r,pg.evaluate("cnt()"),pg.evaluate("ENDS"),pg.evaluate("BAD"),pg.evaluate("EX"),flush=True)
    print(errs);b.close()
