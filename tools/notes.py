from PIL import ImageFont
import os
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts')+'/'
def font(w,s): return ImageFont.truetype(F+{'xb':'Inter-ExtraBold.otf','b':'Inter-Bold.otf','sb':'Inter-SemiBold.otf','m':'Inter-Medium.otf','r':'Inter-Regular.otf'}[w],s)
from PIL import Image, ImageDraw
W,H=1080,1350
BG=(255,253,247); YEL=(227,170,30); TXT=(28,28,30); GREY=(142,142,147); LINE=(230,228,220)
def wrap(d,t,f,maxw):
    out=[]
    for para in t.split('\n'):
        words=para.split(' '); cur=''
        for w in words:
            tt=(cur+' '+w).strip()
            if d.textlength(tt,font=f)<=maxw: cur=tt
            else: out.append(cur); cur=w
        out.append(cur)
    return out
def slide(title,body,out,date='2 de janeiro de 2027 às 18:20',big=False,page=None):
    img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
    # status + nav bar
    d.text((60,40),'18:20',font=font('sb',34),fill=TXT)
    d.text((60,120),'‹ Notas',font=font('m',40),fill=YEL)
    d.text((W-200,120),'Feito',font=font('sb',40),fill=YEL)
    d.line((0,190,W,190),fill=LINE,width=2)
    d.text(((W-d.textlength(date,font=font('r',28)))/2,215),date,font=font('r',28),fill=GREY)
    y=290; x=70; maxw=W-140
    tf=font('xb',104 if big else 80)
    for l in wrap(d,title,tf,maxw):
        d.text((x,y),l,font=tf,fill=TXT); y+=int(tf.size*1.22)
    y+=30
    bf=font('m',60 if not big else 56)
    for l in wrap(d,body,bf,maxw):
        if l=='': y+=30; continue
        d.text((x,y),l,font=bf,fill=TXT); y+=int(bf.size*1.38)
    if page: d.text((W-150,H-80),page,font=font('m',30),fill=GREY)
    img.save(out,quality=93)
