import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from m3d import em, appgrid, W, H
from forte_fraco import char
from PIL import Image, ImageDraw, ImageFilter
C='/home/claude/posts/fotos/cand/'
def card(path,size,box=None,radius=40):
    im=Image.open(path).convert('RGB')
    if box: im=im.crop(box)
    w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((size,size),Image.LANCZOS)
    m=Image.new('L',(size,size),0); ImageDraw.Draw(m).rounded_rectangle((0,0,size-1,size-1),radius=radius,fill=255)
    out=Image.new('RGBA',(size,size)); out.paste(im,(0,0),m); return out
def phone(path,h):
    im=Image.open(path).convert('RGB'); s=(h-24)/im.height; im=im.resize((int(im.width*s),h-24),Image.LANCZOS)
    f=Image.new('RGBA',(im.width+24,h),(0,0,0,0)); d=ImageDraw.Draw(f); d.rounded_rectangle((0,0,f.width-1,h-1),radius=44,fill=(20,20,24))
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1),radius=34,fill=255); f.paste(im,(12,12),m); return f
def put(img,im,x,y):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); sh.putalpha(im.split()[3].point(lambda a:int(a*0.28)))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)),(x,y+14)); img.alpha_composite(im,(x,y))
def half(img,y0,h,who,it):
    ch=char(who,h-40,380); img.alpha_composite(ch,(30+(380-ch.width)//2,y0+h-ch.height-15))
    p=em('point_right_3d',140); img.alpha_composite(p,(425,y0+(h-140)//2))
    put(img,it,W-40-it.width,y0+(h-it.height)//2-6)
def slide(out,top,bottom,boy='musculado',weak='desnutrido'):
    img=Image.new('RGBA',(W,H),(255,255,255,255)); h=H//2
    half(img,0,h,boy,top); half(img,h,H-h,weak,bottom)
    ImageDraw.Draw(img).rectangle((30,h-2,W-30,h+2),fill=(20,20,24))
    img.convert('RGB').save(out,quality=94); print(out)
if __name__=='__main__':
    O='/home/claude/posts/comida/'; os.makedirs(O,exist_ok=True); S=470
    sl=[
     (card(C+'p566566.jpg',S),card(C+'p32798955.jpg',S,box=(330,200,1130,800))),
     (card(C+'p1247677.jpg',S),card(C+'px-burgers.jpg',S)),
     (card(C+'px-berries.jpg',S),card(C+'p13060679.jpg',S)),
     (card(C+'p725991.jpg',S),card(C+'p4773767.jpg',S)),
     (phone('/home/claude/My-Super-Coach/app-screens/nutri.jpg',600),appgrid(420)),
    ]
    for i,(t,b) in enumerate(sl,1): slide(f'{O}{i:02d}.jpg',t,b)
    ims=[Image.open(f'{O}{i:02d}.jpg').resize((324,405)) for i in range(1,6)]
    c=Image.new('RGB',(334*5,405),(200,200,200))
    for i,im in enumerate(ims): c.paste(im,(i*334,0))
    c.save(O+'preview.jpg')
