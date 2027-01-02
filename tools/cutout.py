import sys
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from collections import deque
def cut(src,dst,tol=50):
    im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(int); h,w,_=a.shape
    bg=(a.min(axis=2)>255-tol)  # near-white or light grey
    mask=np.zeros((h,w),bool); q=deque()
    for x in range(w):
        for y in (0,h-1): 
            if bg[y,x]: q.append((y,x)); mask[y,x]=True
    for y in range(h):
        for x in (0,w-1):
            if bg[y,x] and not mask[y,x]: q.append((y,x)); mask[y,x]=True
    while q:
        y,x=q.popleft()
        for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
            ny,nx=y+dy,x+dx
            if 0<=ny<h and 0<=nx<w and bg[ny,nx] and not mask[ny,nx]:
                mask[ny,nx]=True; q.append((ny,nx))
    from scipy import ndimage
    white=(a.min(axis=2)>244)&~mask
    lab,n=ndimage.label(white)
    if n:
        sizes=ndimage.sum(white,lab,range(1,n+1))
        big=np.isin(lab,[i+1 for i,s in enumerate(sizes) if s>4000])
        mask|=big
    alpha=Image.fromarray(np.where(mask,0,255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
    out=im.convert('RGBA'); out.putalpha(alpha); out=out.crop(out.getbbox()); out.save(dst); print(dst,out.size)
for s in sys.argv[1:]: cut(s, s.replace('.png','-recorte.png'))
