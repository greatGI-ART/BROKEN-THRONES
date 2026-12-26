from playwright.sync_api import sync_playwright
from PIL import Image,ImageStat
import os
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1024,'height':500})
    pg.goto('http://localhost:8765/game.html');pg.wait_for_timeout(2500)
    pg.evaluate("""(async()=>{await document.fonts.load("700 80px Cinzel");const d=document.createElement('div');d.style.cssText='position:fixed;top:0;left:0;width:1024px;height:500px;z-index:99999;background:#0d0b09 url(tt.webp) 50% 20%/1120px auto no-repeat';
    d.innerHTML='<div style="position:absolute;top:0;left:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(10,7,4,0) 45%,rgba(10,7,4,.55) 66%,rgba(10,7,4,.88) 100%)"></div><div style="position:absolute;left:0;right:0;bottom:44px;text-align:center;font:700 70px Cinzel;letter-spacing:.05em;color:#f0cf86;text-shadow:0 2px 0 #3a2408,0 4px 22px #000">The Broken Thrones</div>';document.body.appendChild(d);})()""");pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/ban.png');b.close()
O='store/';Image.open('/tmp/ban.png').convert('RGB').save(O+'Store banner.png')
Image.open('broken-thrones/web/icon-512.png').convert('RGBA').save(O+'Store icon.png')
L=[('shots4/h02','1 Battle'),('shots3/map','2 The map'),('shots3/letter','3 A letter from Trevelle'),('shots2/g05','4 Siege'),('shots3/black','5 Black sails'),('shots3/map2','6 Marching'),('shots/diplo','7 Diplomacy'),('shots3/kneel','8 High King')]
for f,n in L:Image.open(f+'.png').convert('RGB').save(O+'Screenshot '+n+'.png')
o=Image.new('RGB',(1300,1360))
for i,(f,n) in enumerate(L):o.paste(Image.open(O+'Screenshot '+n+'.png').resize((430,242)),((i%3)*435,(i//3)*246))
o.paste(Image.open(O+'Store banner.png'),(0,745));o.save('/tmp/v2.jpg')
for n in sorted(os.listdir(O)):x=Image.open(O+n);print(n,x.size,x.mode,os.path.getsize(O+n)//1024,'KB')
