from playwright.sync_api import sync_playwright
import json,base64
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page();pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(4000)
  d=pg.evaluate("""()=>{cNew();cBuild();const e=a=>{let s='';const u=new Uint8Array(a.buffer);for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode.apply(null,u.subarray(i,i+8192));return btoa(s);};return {pix:e(PIX),sea:e(DSEA),dep:e(DEP),der:e(DER),seeds:CBASE.map(s=>({x:s.x,y:s.y,k:s.k,i:s.i,ic:s.k==='p'?PROV[s.i].ic:NB[s.k].ic})),prov:PROV.map(p=>({id:p.id,x:p.x,y:p.y,w:!!p.walls,ic:p.ic}))};}""")
  for k in('pix','sea','dep','der'):open('m_%s.bin'%k,'wb').write(base64.b64decode(d.pop(k)))
  json.dump(d,open('m.json','w'));print(d['seeds'][:8],len(d['prov']));b.close()
