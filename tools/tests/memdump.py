# where the memory really goes, from the browser's own accounting
from playwright.sync_api import sync_playwright
import json,sys,collections
def dump(br):
    ev=[];done=[]
    f=lambda d:ev.extend(d['value']);g=lambda d:done.append(1)
    br.on('Tracing.dataCollected',f);br.on('Tracing.tracingComplete',g)
    br.send('Tracing.start',{'transferMode':'ReportEvents','traceConfig':{'includedCategories':['disabled-by-default-memory-infra'],'excludedCategories':['*'],'memoryDumpConfig':{'triggers':[]}}})
    r=br.send('Tracing.requestMemoryDump',{'levelOfDetail':'detailed'});br.send('Tracing.end')
    return ev,done
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':800,'height':360},device_scale_factor=2)
    br=b.new_browser_cdp_session();cd=pg.context.new_cdp_session(pg)
    def show(tag):
        cd.send('HeapProfiler.collectGarbage');pg.wait_for_timeout(800);ev,done=dump(br)
        for _ in range(60):
            if done:break
            pg.wait_for_timeout(200)
        T=collections.defaultdict(lambda:collections.defaultdict(int));tot={};names={}
        for e in ev:
            if e.get('name')=='process_name':names[e['pid']]=e['args']['name']
            d=e.get('args',{}).get('dumps')
            if not d:continue
            if d.get('process_totals'):tot[e['pid']]=int(d['process_totals'].get('private_footprint_bytes') or d['process_totals'].get('resident_set_bytes') or '0',16)>>20
            for k,v in (d.get('allocators') or {}).items():
                a=v.get('attrs',{});z=a.get('effective_size') or a.get('size')
                if z and z['type']=='scalar':
                    n=int(z['value'],16)
                    if '/' not in k:T[e['pid']][k]+=n
                    elif k.count('/')==1 and n>6e6:T[e['pid']]['   '+k]+=n
        print('##',tag)
        for pid in tot:
            if tot[pid]>60 or 'ender' in names.get(pid,''):print(' ',names.get(pid),tot[pid],'MB',{k:v>>20 for k,v in sorted(T[pid].items(),key=lambda q:-q[1])[:16] if v>>20>2})
        sys.stdout.flush()
    pg.goto('about:blank');pg.wait_for_timeout(500);show('empty page')
    pg.goto('http://localhost:8765/old.html');pg.wait_for_timeout(3000);show('title')
    pg.evaluate("cStart(true);0");pg.wait_for_timeout(3000);pg.evaluate("p2Go(true);0");pg.wait_for_timeout(5500);pg.evaluate("['scene','cdlg','title'].forEach(i=>$(i).style.display='none');0");pg.wait_for_timeout(2500);show('campaign map')
    for r in range(2):
      pg.evaluate("""(()=>{started=false;$('camp').style.display='none';const mk=()=>['Archers','Horse archers','Crossbowmen','Spearmen','Swordsmen','Pikemen','Axemen','Heavy cavalry','Light cavalry','Spearmen'].map(t=>U(t));CB={mine:{u:[]},foe:{u:[]},done:()=>{}};launchBattle({land:'arden_fields',map:'odei_open',siege:false,A:mk(),B:mk(),enemy:'Trevelle',winter:false,wx:'clear'});})();0""")
      pg.wait_for_timeout(1500);pg.evaluate("if(DEPLOY)endDeploy();0");pg.wait_for_timeout(5000);show('battle %d'%(r+1))
    b.close()
