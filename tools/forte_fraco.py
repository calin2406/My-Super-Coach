import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from m3d import font, em, shadow, appgrid, appicon, W, H
from PIL import Image, ImageDraw
P='/home/claude/posts/personagens/'
def char(name,hmax,wmax):
    im=Image.open(P+name+'-recorte.png').convert('RGBA'); s=min(hmax/im.height,wmax/im.width)
    return im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
def grad(img,y0,h,c1,c2):
    d=ImageDraw.Draw(img)
    for i in range(h):
        t=i/max(h-1,1); d.line((0,y0+i,W,y0+i),fill=tuple(int(c1[k]+(c2[k]-c1[k])*t) for k in range(3)))
def wrap(d,text,f,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def half(img,y0,h,good,who,item_img,label):
    c1,c2=((20,140,95),(8,90,60)) if good else ((170,40,48),(105,18,26))
    grad(img,y0,h,c1,c2); d=ImageDraw.Draw(img)
    ch=char(who,h-50,430); shadow(img,ch,40+(430-ch.width)//2,y0+h-ch.height-20,blur=14,off=8,alpha=110)
    rx0,rx1=500,W-40; cx=(rx0+rx1)//2
    tag='FORTE' if good else 'FRACO'; tf=font('xb',34); tw=d.textlength(tag,font=tf)+48
    d.rounded_rectangle((cx-tw/2,y0+34,cx+tw/2,y0+92),radius=29,fill=(255,255,255))
    d.text((cx-tw/2+24,y0+41),tag,font=tf,fill=c2)
    shadow(img,item_img,cx-item_img.width//2,y0+118,blur=16,off=12,alpha=100)
    d=ImageDraw.Draw(img); f=font('xb',58)
    while True:
        lines=wrap(d,label,f,rx1-rx0)
        if len(lines)<=3 and all(d.textlength(l,font=f)<=rx1-rx0 for l in lines): break
        f=font('xb',f.size-4)
    y=y0+118+item_img.height+26
    for l in lines:
        d.text((cx-d.textlength(l,font=f)/2+3,y+3),l,font=f,fill=(0,0,0,120))
        d.text((cx-d.textlength(l,font=f)/2,y),l,font=f,fill=(255,255,255)); y+=f.size+8
def slide(out,top,bottom,title=None,boy='musculado',weak='desnutrido'):
    img=Image.new('RGBA',(W,H),(12,12,16,255)); y=0
    if title:
        d=ImageDraw.Draw(img); f=font('xb',54)
        while d.textlength(title,font=f)>W-60: f=font('xb',f.size-2)
        d.text(((W-d.textlength(title,font=f))/2,38),title,font=f,fill=(255,255,255)); y=130
    h=(H-y)//2
    half(img,y,h,True,boy,*top); half(img,y+h,H-y-h,False,weak,*bottom)
    ImageDraw.Draw(img).rectangle((0,y+h-5,W,y+h+5),fill=(12,12,16))
    img.convert('RGB').save(out,quality=93); print(out)
if __name__=='__main__':
    O='/home/claude/posts/forte/'; os.makedirs(O,exist_ok=True); S=230
    slides=[
     ((em('person_in_bed_3d_default',S),'Dorme 8 horas'),(em('mobile_phone_3d',S),'Scroll no TikTok até às 3h'),'A diferença está nos hábitos 👇'.replace(' 👇','')),
     ((em('man_lifting_weights_3d_default',S),'Treina 4x por semana'),(em('spiral_calendar_3d',S),'"Segunda-feira começo"'),None),
     ((em('poultry_leg_3d',S),'Proteína em todas as refeições'),(em('hamburger_3d',S),'Fast food 5x por semana'),None),
     ((em('running_shoe_3d',S),'10 mil passos por dia'),(em('couch_and_lamp_3d',S),'10 horas no sofá'),None),
     ((em('lotion_bottle_3d',S),'Protetor solar todos os dias'),(em('soap_3d',S),'Lava a cara com gel de banho'),None),
     ((em('person_in_lotus_position_3d_default',S),'10 minutos de calma por dia'),(em('exploding_head_3d',S),'Stress 24 horas por dia'),None),
     ((appicon(S),'My Super Coach: treino, comida, pele e mente'),(appgrid(S),'9 apps instaladas e não usa nenhuma'),None),
    ]
    for i,(t,b,ti) in enumerate(slides,1): slide(f'{O}f{i:02d}.jpg',t,b,ti)
