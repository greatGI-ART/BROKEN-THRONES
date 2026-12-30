from sgsim import *
with sync_playwright() as p:
    errs=[];b,pg=boot(p,errs);reqs=[];pg.on('response',lambda r:reqs.append((r.url[-14:],r.status)) if 'sfx' in r.url else None)
    for n in (19,20):print(n,pg.evaluate("n=>{ACH={u:{},s:{},seed:1};cNew();PROV.forEach((q,i)=>CS.prov[q.id]=i<n?'caelan':'odei');achCheck();return [!!ACH.u.rg,localStorage.getItem('tbt_errs')]}",n))
    pg.evaluate("MUS.on=true;MUS.unlocked=true;achCheer();0");pg.wait_for_timeout(1200);print('cheer file',reqs,errs);b.close()
