import re, io, os, math, random, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageChops
import cairosvg
KIT='/tmp/kit/kandela_assets'
NIGHT=(6,14,30);DUSK=(18,35,63);DUSK2=(27,47,82);ASH=(240,237,231);EMBER=(196,98,45);GOLD=(255,186,60);SAND=(216,207,192);SMOKE=(143,135,124);DEEP=(184,122,0)
hexs=lambda c:'#%02X%02X%02X'%c
def mix(a,b,t): return tuple(int(round(a[i]+(b[i]-a[i])*t)) for i in range(3))
BRI=glob.glob(KIT+'/typography/fonts/print/Bricolage*.ttf')[0]; DM=[f for f in glob.glob(KIT+'/typography/fonts/print/DMSans*.ttf') if 'Italic' not in f][0]
_fc={}
def _font(path,size,vals):
    k=(path,size,tuple(sorted(vals.items())))
    if k in _fc: return _fc[k]
    f=ImageFont.truetype(path,size); ax=f.get_variation_axes(); names=[(a['name'].decode() if isinstance(a['name'],bytes) else a['name']) for a in ax]
    f.set_variation_by_axes([vals.get(n,a['default']) for n,a in zip(names,ax)]); _fc[k]=f; return f
def bri(size,wght=780,opsz=None): return _font(BRI,size,{'Weight':wght,'Optical Size':opsz or min(96,max(12,size/2)),'Width':100})
def dm(size,wght=400): return _font(DM,size,{'Weight':wght,'Optical Size':14 if size<28 else min(40,size/2)})
def tw(d,t,f,track=0): return sum(d.textlength(c,font=f)+track for c in t)-track if track else d.textlength(t,font=f)
def text(d,xy,t,f,fill,anchor='l',track=0):
    x,y=xy; w=tw(d,t,f,track)
    if anchor=='m': x-=w/2
    elif anchor=='r': x-=w
    if not track: d.text((x,y),t,font=f,fill=fill); return w
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+track
    return w
def wrap(d,t,f,maxw):
    out=[]
    for p in t.split('\n'):
        cur=''
        for w in p.split():
            tt=(cur+' '+w).strip()
            if d.textlength(tt,font=f)<=maxw: cur=tt
            else: out.append(cur); cur=w
        out.append(cur)
    return out
def para(d,x,y,t,f,fill,maxw,lh=1.4,anchor='l'):
    for l in wrap(d,t,f,maxw):
        text(d,(x if anchor=='l' else x+maxw/2,y),l,f,fill,anchor); y+=int(f.size*lh)
    return y
def _strip_meta(s): return re.sub(r'<metadata>.*?</metadata>','',s,flags=re.S)
SYM=_strip_meta(open(KIT+'/lockups/symbol_on-night.svg').read())
PATHS=re.findall(r'<path[^>]*?d="([^"]+)"',SYM)   # [leftK, rightK, flame]
def _rgba(svg,w=None,h=None):
    b=cairosvg.svg2png(bytestring=svg.encode(),output_width=w,output_height=h); return Image.open(io.BytesIO(b)).convert('RGBA')
def mark(w,ash=ASH,gold=GOLD,dots=True):
    vb=(70,75,1704,1115) if dots else (320,80,1210,1105)
    body=f'<path fill="{hexs(ash)}" fill-rule="evenodd" d="{PATHS[0]}"/><path fill="{hexs(gold)}" fill-rule="evenodd" d="{PATHS[1]}"/><path fill="{hexs(gold)}" fill-rule="evenodd" d="{PATHS[2]}"/>'
    if dots: body+=''.join(f'<circle cx="{x}" cy="{y}" r="78" fill="{hexs(c)}"/>' for x in (168.4,1676.5) for y,c in ((566.2,ash),(861.1,gold)))
    return _rgba(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}">{body}</svg>',w=w)
def flame(h,color=GOLD): return _rgba(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="745 85 345 1095"><path fill="{hexs(color)}" fill-rule="evenodd" d="{PATHS[2]}"/></svg>',h=h)
def _lk(fn,w,ash,gold):
    s=_strip_meta(open(KIT+'/lockups/'+fn).read()); s=re.sub(r'<rect[^>]*/>','',s,count=1); s=s.replace('#F0EDE7',hexs(ash)).replace('#FFBA3C',hexs(gold)); return _rgba(s,w=w)
def lockup(w,ash=ASH,gold=GOLD): return _lk('lockup_stacked_on-night.svg',w,ash,gold)
def wordmark(w,ash=ASH,gold=GOLD): return _lk('wordmark_on-night.svg',w,ash,gold)
def paste(c,im,xy,anchor='lt',alpha=1.0):
    x,y=xy; w,h=im.size
    if anchor[0]=='m': x-=w/2
    elif anchor[0]=='r': x-=w
    if anchor[1]=='m': y-=h/2
    elif anchor[1]=='b': y-=h
    if alpha<1: im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*alpha)))
    x,y=int(x),int(y)
    if x<0 or y<0 or x+w>c.width or y+h>c.height:
        big=Image.new('RGBA',c.size,(0,0,0,0)); sx,sy=max(0,-x),max(0,-y); ex,ey=min(w,c.width-x),min(h,c.height-y)
        if ex>sx and ey>sy: big.paste(im.crop((sx,sy,ex,ey)),(max(0,x),max(0,y))); c.alpha_composite(big)
    else: c.alpha_composite(im,(x,y))
_gl={}
def glow(c,cx,cy,r,color=GOLD,strength=.35):
    k=(int(r),color)
    if k not in _gl:
        n=int(r*2); yy,xx=np.mgrid[0:n,0:n]; a=np.clip(1-np.hypot(xx-r,yy-r)/r,0,1)**2.2
        arr=np.zeros((n,n,4),np.uint8); arr[...,:3]=color; arr[...,3]=(a*255).astype(np.uint8); _gl[k]=Image.fromarray(arr,'RGBA')
    g=_gl[k].copy(); g.putalpha(g.getchannel('A').point(lambda v:int(v*strength))); paste(c,g,(cx-r,cy-r))
def grain(c,amount=.03,seed=7):
    rng=np.random.default_rng(seed); n=rng.normal(0,255*amount,(c.height,c.width)).astype(np.int16)
    a=np.array(c.convert('RGB')).astype(np.int16)+n[...,None]; return Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGB').convert('RGBA')
def canvas(w,h,bg=NIGHT): return Image.new('RGBA',(w,h),bg+(255,))
_fl={}
def fsprite(h,col):
    k=(h,col)
    if k not in _fl: _fl[k]=flame(h,col)
    return _fl[k]
def river(c,x0,x1,y0,y1,p0=0.0,p1=1.0,seed=3,gap=70,tone=DUSK2):
    rng=random.Random(seed); rows=max(2,int((y1-y0)/(gap*1.05)))
    for r in range(rows):
        y=y0+(r+.5)*(y1-y0)/rows
        for k in range(int((x1-x0)/gap)+2):
            x=x0+k*gap+(gap/2 if r%2 else 0)+rng.uniform(-6,6)
            p=p0+(p1-p0)*((x-x0)/(x1-x0)); v=min(1,max(0,p+(rng.random()-.5)*.34+.1*math.sin(x*.006+r)))
            h=int(46+62*v+rng.uniform(-5,5)); col=mix(tone,ASH,v*2) if v<.5 else mix(ASH,GOLD,(v-.5)*2)
            if v>.8: glow(c,x,y,h*.9,GOLD,.12)
            paste(c,fsprite(h,col),(x,y),'mm',.5+.5*v)
def label(d,x,y,t,col=GOLD,size=22): return text(d,(x,y),t.upper(),dm(size,700),col,track=size*.2)
def save(c,path,final=True):
    if path.endswith('.png'): path=path[:-4]+'.jpg'
    os.makedirs(os.path.dirname(path),exist_ok=True); c=grain(c,.03) if final else c; c.convert('RGB').save(path,'JPEG',quality=94,subsampling=0,optimize=True)
def pill(c,xy,lab,fg=NIGHT,bg=GOLD,size=34,padx=46,h=96):
    d=ImageDraw.Draw(c); f=dm(size,700); w=int(d.textlength(lab,font=f))+padx*2; x,y=xy
    d.rounded_rectangle([x,y,x+w,y+h],radius=h//2,fill=bg); d.text((x+w/2,y+h/2),lab,font=f,fill=fg,anchor='mm'); return w
def bullet_list(d,x,y,items,f,fill,maxw,gap=26,dot=GOLD):
    for t in items:
        d.ellipse([x,y+f.size*.42-9,x+18,y+f.size*.42+9],fill=dot); y=para(d,x+44,y,t,f,fill,maxw-44,1.3)+gap
    return y
def sheet(files,out,cols,tw_=360):
    ims=[Image.open(f).convert('RGB') for f in files]; th=int(tw_*ims[0].height/ims[0].width); rows=(len(ims)+cols-1)//cols
    S=Image.new('RGB',(cols*tw_+(cols+1)*10,rows*th+(rows+1)*10),(30,30,30))
    for i,im in enumerate(ims): S.paste(im.resize((tw_,th),Image.LANCZOS),(10+(i%cols)*(tw_+10),10+(i//cols)*(th+10)))
    S.save(out); return out
