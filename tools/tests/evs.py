from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);pg.evaluate("cStart(true);0");pg.wait_for_timeout(2500)
    for l in pg.evaluate("""(()=>{if(!SEV.added64){SEV.push(...SEV64,...KBM);SEV.added64=1;}return SEV.map(e=>e.id+' | '+e.t+(e.pri?' | PRI':'')+(KBNOW.includes(e.id)?' | NOW':'')+' | '+String(e.when).slice(4))})()"""):print(l)
    b.close()
