from PIL import Image
import json,base64,io
D='/home/claude/m3d/sq/';SC=.84;o={}
def enc(im,q,aq=100):
    f=io.BytesIO();im.save(f,'WEBP',quality=q,method=6,alpha_quality=aq);return 'data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()
for kd in 't_sword t_spear t_rider v_sword v_spear v_bow o_spear o_knight o_hbow y_sword y_spear r_pike m_sword m_spear m_knight m_hbow a_light'.split():
    I=json.load(open(D+kd+'.json'));a=Image.open(D+kd+'.png');n=Image.open(D+kd+'_m.png');w,h=round(I['w']*SC),round(I['h']*SC);X=Image.new('RGBA',(w*12,h*2));Y=Image.new('L',(w*12,h*2))
    for r in(0,1):
        for f in range(12):
            bx=(f*I['w'],r*I['h'],(f+1)*I['w'],(r+1)*I['h']);X.paste(a.crop(bx).convert('RGBa').resize((w,h),1).convert('RGBA'),(f*w,r*h));Y.paste(n.crop(bx).resize((w,h),1),(f*w,r*h))
    o[kd]=dict(w=w,h=h,ax=I['ax'],ay=I['ay'],p=round(I['ppm']*SC,3),s=0,a=enc(X,72,55),m=enc(Y,45))
t=json.dumps(o,separators=(',',':'));open('/home/claude/m3d/natfig.json','w').write(t);print(len(o),'figures KB',len(t)//1024)
