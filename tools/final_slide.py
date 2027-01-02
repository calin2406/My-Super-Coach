import sys,math; sys.path.insert(0,'.')
from real import *
from m3d import font, appicon
def T(d,t,f,cx,y,fill=(20,20,24)):
    d.text((cx-d.textlength(t,font=f)/2,y),t,font=f,fill=fill)
def top_block():
    w,h=480,620; im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    T(d,'My Super Coach',font('xb',54),w//2,0)
    ic=appicon(270); im.alpha_composite(ic,((w-270)//2,80))
    T(d,'1 que vale por 10',font('xb',50),w//2,375)
    T(d,'l!nk na b!o',font('xb',62),w//2,445,(16,120,84)); return im
def glyph(d,k,x,y,s):
    c=(255,255,255); m=s//2; cx,cy=x+m,y+m; r=s*0.26
    if k==0: d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=c,width=7)
    elif k==1: d.polygon([(cx,cy-r),(cx+r,cy+r),(cx-r,cy+r)],fill=c)
    elif k==2: d.polygon([(cx-6,cy-r),(cx+r*0.6,cy-r),(cx+2,cy-2),(cx+r*0.7,cy-2),(cx-r*0.5,cy+r),(cx-2,cy+4),(cx-r*0.6,cy+4)],fill=c)
    elif k==3: d.rounded_rectangle((cx-r,cy-r*0.4,cx+r,cy+r*0.4),radius=8,fill=c)
    elif k==4: d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=c); d.ellipse((cx-r*0.3,cy-r*1.2,cx+r*1.2,cy+r*0.3),fill=(0,0,0,0))
    elif k==5:
        pts=[(cx+r*math.cos(a*math.pi/5-math.pi/2)*(1 if a%2==0 else .45),cy+r*math.sin(a*math.pi/5-math.pi/2)*(1 if a%2==0 else .45)) for a in range(10)]; d.polygon(pts,fill=c)
    elif k==6: d.rectangle((cx-r,cy-6,cx+r,cy+6),fill=c); d.rectangle((cx-r,cy-r*0.7,cx-r+12,cy+r*0.7),fill=c); d.rectangle((cx+r-12,cy-r*0.7,cx+r,cy+r*0.7),fill=c)
    elif k==7: d.ellipse((cx-r,cy-r*0.2,cx+r*0.2,cy+r),fill=c); d.ellipse((cx-r*0.2,cy-r*0.2,cx+r,cy+r),fill=c); d.polygon([(cx-r,cy+r*0.4),(cx+r,cy+r*0.4),(cx,cy+r*1.3)],fill=c)
    elif k==8: d.pieslice((cx-r,cy-r,cx+r,cy+r),200,-20,fill=c)
    else: d.text((cx-14,cy-30),'?',font=font('xb',52),fill=c)
def apps10():
    cols=[(249,115,22),(59,130,246),(168,85,247),(14,165,233),(99,102,241),(236,72,153),(34,197,94),(234,179,8),(244,63,94),(20,184,166)]
    s,g=78,14; w=5*s+4*g+20; h=2*s+g+20+130
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,c in enumerate(cols):
        x=10+(i%5)*(s+g); y=14+(i//5)*(s+g)
        d.rounded_rectangle((x,y,x+s,y+s),radius=20,fill=c); glyph(d,i,x,y,s)
        d.ellipse((x+s-24,y-10,x+s+6,y+20),fill=(239,68,68)); d.text((x+s-14,y-9),'!',font=font('b',22),fill='white')
    T(d,'10 apps e usa 0',font('xb',58),w//2,2*s+g+55); return im
if __name__=='__main__':
    import real
    real.put_orig=real.put
    slide('/home/claude/posts/comida/06.jpg',top_block(),apps10r(),shadow=(False,False))

def apps10r():
    spec=[('flexed_biceps_3d_default','FitPro',(255,94,58),(255,42,104)),
          ('fork_and_knife_with_plate_3d','CalCount',(52,199,89),(0,150,80)),
          ('droplet_3d','AquaTrack',(90,200,250),(0,122,255)),
          ('crescent_moon_3d','SleepWell',(88,86,214),(40,30,120)),
          ('person_in_lotus_position_3d_default','ZenMind',(255,204,0),(255,149,0)),
          ('lotion_bottle_3d','SkinLab',(255,182,193),(236,72,153)),
          ('running_shoe_3d','StepUp',(48,209,188),(0,128,128)),
          ('red_heart_3d','HeartIQ',(255,69,58),(170,20,40)),
          ('stopwatch_3d','HIIT Timer',(60,60,67),(20,20,24)),
          ('chart_increasing_3d','Progress',(191,90,242),(120,40,200))]
    s,gx,gy=80,14,50; w=5*s+4*gx+24; h=2*s+gy+36+160
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); fn=font('m',17)
    for i,(e,name,c1,c2) in enumerate(spec):
        x=12+(i%5)*(s+gx); y=14+(i//5)*(s+gy)
        tile=Image.new('RGBA',(s,s)); td=ImageDraw.Draw(tile)
        for k in range(s):
            t=k/(s-1); td.line((0,k,s,k),fill=tuple(int(c1[j]+(c2[j]-c1[j])*t) for j in range(3))+(255,))
        m=Image.new('L',(s,s),0); ImageDraw.Draw(m).rounded_rectangle((0,0,s-1,s-1),radius=19,fill=255)
        ic=Image.new('RGBA',(s,s),(0,0,0,0)); ic.paste(tile,(0,0),m)
        ic.alpha_composite(em(e,54),(13,13)); im.alpha_composite(ic,(x,y))
        d.ellipse((x+s-22,y-9,x+s+6,y+19),fill=(255,59,48)); T(d,str(3+i*7%40),font('b',15),x+s-8,y-6,(255,255,255))
        nm=name
        while d.textlength(nm,font=fn)>s+10: nm=nm[:-1]
        T(d,nm,fn,x+s//2,y+s+6,(60,60,67))
    T(d,'10 apps e usa 0',font('xb',58),w//2,2*s+gy+80); return im
