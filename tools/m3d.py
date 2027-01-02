import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=os.path.dirname(os.path.abspath(__file__))
def font(w,s): return ImageFont.truetype(os.path.join(D,'fonts',{'xb':'Inter-ExtraBold.otf','b':'Inter-Bold.otf','m':'Inter-Medium.otf'}[w]),s)
W,H=1080,1350
def em(name,size):
    im=Image.open(os.path.join(D,name+'.png')).convert('RGBA'); return im.resize((size,size),Image.LANCZOS)
def shadow(img,im,x,y,blur=18,off=14,alpha=90):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); sh.putalpha(im.split()[3].point(lambda a:int(a*alpha/255)))
    sh=sh.filter(ImageFilter.GaussianBlur(blur)); img.alpha_composite(sh,(x,y+off)); img.alpha_composite(im,(x,y))
def ctext(d,t,f,y,fill,cx=W//2):
    d.text((cx-d.textlength(t,font=f)/2,y),t,font=f,fill=fill)
def half(img,y0,h,bg,who,item,label,tag,tagcol,item_img=None):
    d=ImageDraw.Draw(img); d.rectangle((0,y0,W,y0+h),fill=bg)
    shadow(img,em(who,380),60,y0+(h-380)//2-10)
    if item_img is None: item_img=em(item,300)
    shadow(img,item_img,W-60-item_img.width,y0+(h-item_img.height)//2-40)
    d=ImageDraw.Draw(img)
    f=font('xb',62)
    while d.textlength(label,font=f)>500: f=font('xb',f.size-4)
    cx=min(W-60-item_img.width//2, W-30-d.textlength(label,font=f)/2)
    ctext(d,label,f,y0+h-130,(255,255,255),cx)
    tw=d.textlength(tag,font=font('xb',34))+44
    d.rounded_rectangle((40,y0+30,40+tw,y0+88),radius=29,fill=tagcol); d.text((62,y0+38),tag,font=font('xb',34),fill=(255,255,255))
def slide(out,top,bottom,title=None):
    img=Image.new('RGBA',(W,H),(0,0,0,255)); d=ImageDraw.Draw(img); y=0
    if title:
        d.rectangle((0,0,W,150),fill=(12,12,16)); ctext(d,title,font('xb',56),45,(255,255,255)); y=150
    h=(H-y)//2
    half(img,y,h,(16,120,84),*top,'FAZ',(255,255,255,0) if False else (5,80,55))
    half(img,y+h,H-y-h,(150,32,40),*bottom,'NÃO FAZ',(100,15,22))
    d=ImageDraw.Draw(img); d.rectangle((0,y+h-4,W,y+h+4),fill=(12,12,16))
    img.convert('RGB').save(out,quality=93)
def appgrid(size):
    p=Image.new('RGBA',(size,size),(0,0,0,0)); d=ImageDraw.Draw(p)
    cols=[(249,115,22),(59,130,246),(168,85,247),(14,165,233),(99,102,241),(236,72,153),(34,197,94),(234,179,8),(244,63,94)]
    g=size//3
    for i,c in enumerate(cols):
        x=(i%3)*g+8; y=(i//3)*g+8; d.rounded_rectangle((x,y,x+g-16,y+g-16),radius=g//4,fill=c)
        d.ellipse((x+g-46,y-6,x+g-10,y+30),fill=(239,68,68)); d.text((x+g-34,y-4),'!',font=font('b',26),fill='white')
    return p
def appicon(size):
    ic=Image.open(os.path.join(D,'appicon.png')).convert('RGBA').resize((size,size),Image.LANCZOS)
    m=Image.new('L',(size,size),0); ImageDraw.Draw(m).rounded_rectangle((0,0,size-1,size-1),radius=size//5,fill=255)
    out=Image.new('RGBA',(size,size),(0,0,0,0)); out.paste(ic,(0,0),m); return out
