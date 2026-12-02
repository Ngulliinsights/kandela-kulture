import sys,subprocess,shutil,wave; sys.path.insert(0,'/mnt/user-data/outputs/kandela_social/source')
from sg import *
import imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); W,H,FPS=1080,1920,30; SR=44100; BASE='/mnt/user-data/outputs/kandela_social/motion'; os.makedirs(BASE,exist_ok=True)
ease=lambda t:t*t*(3-2*t); clamp=lambda v,a=0,b=1:max(a,min(b,v)); EO=lambda t:1-(1-clamp(t))**3
def fade(t,a,b): return ease(clamp((t-a)/(b-a)))
# ---------- audio ----------
def synth(events,dur,pad=None):
    n=int(dur*SR); y=np.zeros(n)
    for f,t0,d,a in events:
        i0=int(t0*SR); m=min(n-i0,int(d*SR)); 
        if m<=0: continue
        t=np.arange(m)/SR; env=np.minimum(1,t/0.012)*np.exp(-t*(3.2/d)*1.4); y[i0:i0+m]+=a*env*(np.sin(2*np.pi*f*t)+.28*np.sin(2*np.pi*2*f*t)+.08*np.sin(2*np.pi*3*f*t))
    if pad:
        for f,t0,t1,a in pad:
            i0,i1=int(t0*SR),min(n,int(t1*SR)); t=np.arange(i1-i0)/SR; env=np.sin(np.pi*t/(t1-t0))**2; y[i0:i1]+=a*env*(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t))
    y=y/max(1e-6,np.abs(y).max())*.55; return (y*32767).astype(np.int16)
def wav(path,y):
    with wave.open(path,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
def encode(frames_dir,audio,out,n):
    cmd=[FF,'-y','-loglevel','error','-framerate',str(FPS),'-i',f'{frames_dir}/f%04d.png']+(['-i',audio] if audio else [])+['-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-preset','medium','-movflags','+faststart']+(['-c:a','aac','-b:a','128k','-shortest'] if audio else [])+[out]
    subprocess.run(cmd,check=True)
def bg():
    c=canvas(W,H); return c
PENT=[0,2,4,7,9]; note=lambda k,base=196: base*2**((PENT[k%5]+12*(k//5))/12)
# ---------- M1: The Lighting (8 s loop) ----------
def lighting():
    D=8.0; N=int(D*FPS); fd='/tmp/fr_light'; shutil.rmtree(fd,ignore_errors=True); os.makedirs(fd)
    cols,rows,sp=8,9,100; cx0,cy0=W/2,860; pts=[(cx0+(i-(cols-1)/2)*sp,cy0+(j-(rows-1)/2)*sp,i,j) for j in range(rows) for i in range(cols)]
    ci,cj=3,4; rng=random.Random(4); td={}
    for x,y,i,j in pts: dist=abs(i-ci)+abs(j-cj); td[(i,j)]=0.7+dist*0.30+rng.uniform(0,.12)
    ev=[(note(d_,196),0.7+d_*0.30,2.4,.5) for d_ in range(0,13)]; ev+=[(note(k,392),5.2+k*.12,1.6,.22) for k in range(5)]
    wav('/tmp/light.wav',synth(ev,D,pad=[(98,0.2,7.9,.35)]))
    mk=mark(112,dots=False); base=bg()
    for n in range(N):
        t=n/FPS; c=base.copy(); full=fade(t,4.6,6.4); out=1-fade(t,7.55,8.0)
        glow(c,W/2,860,820,GOLD,(.04+.20*full)*out)
        for x,y,i,j in pts:
            v=fade(t,td[(i,j)],td[(i,j)]+.55)*out
            if v>.02:
                rr=15+int(((i*7+j*13)%5)); glow(c,x,y,100,GOLD,.08+.30*v); ImageDraw.Draw(c).ellipse([x-rr,y-rr,x+rr,y+rr],fill=mix(mix(DUSK2,GOLD,v),ASH,.28*(((i*5+j*3)%4)/3)*v))
            else: ImageDraw.Draw(c).ellipse([x-15,y-15,x+15,y+15],fill=DUSK2)
        paste(c,mk,(84,262),alpha=1.0)
        d=ImageDraw.Draw(c)
        for k,(s,a,b) in enumerate((('One flame.',5.0,5.7),('Pass it on.',5.7,6.4))):
            v=fade(t,a,b)*out
            if v>0: txt=Image.new('RGBA',(W,140),(0,0,0,0)); ImageDraw.Draw(txt).text((W/2,70),s,font=bri(72,800),fill=ASH+(int(255*v),),anchor='mm'); c.alpha_composite(txt,(0,1330+k*84-30+int((1-v)*14)))
        v=fade(t,6.6,7.2)*out
        if v>0: txt=Image.new('RGBA',(W,80),(0,0,0,0)); ImageDraw.Draw(txt).text((W/2,40),'@kandelakulture',font=dm(34,700),fill=GOLD+(int(255*v),),anchor='mm'); c.alpha_composite(txt,(0,1480))
        c.convert('RGB').save(f'{fd}/f{n:04d}.png')
    encode(fd,'/tmp/light.wav',BASE+'/the-lighting-loop-8s.mp4',N); Image.open(f'{fd}/f{int(5.9*FPS):04d}.png').save(BASE+'/the-lighting-poster.png'); print('lighting ok')
# ---------- M2: Two ways to know someone (12 s) ----------
def twoways():
    D=12.0; N=int(D*FPS); fd='/tmp/fr_two'; shutil.rmtree(fd,ignore_errors=True); os.makedirs(fd)
    ev=[(note(k,220),t0,1.4,.45) for k,t0 in ((0,.5),(2,1.1),(0,1.9),(2,2.5))]+[(note(k,262),4.0+i*.28,1.3,.4) for i,k in enumerate((0,1,2,3))]+[(note(k,196),7.2+i*.18,2.2,.4) for i,k in enumerate((0,2,4))]+[(note(k,392),10.2+i*.2,1.8,.3) for i,k in enumerate((0,2,4,5))]
    wav('/tmp/two.wav',synth(ev,D,pad=[(110,0.1,11.8,.3)])); mk=mark(112,dots=False); cy=1000; ar=mix(ASH,NIGHT,.45)
    def caption(c,main,sub,v,y=470):
        if v<=0: return
        L=Image.new('RGBA',(W,300),(0,0,0,0)); d=ImageDraw.Draw(L); d.text((84,20),main,font=bri(104,800),fill=ASH+(int(255*v),)); d.text((84,150),sub,font=dm(38),fill=mix(ASH,NIGHT,.28)+(int(255*v),)); c.alpha_composite(L,(0,y-int((1-v)*18)))
    for n in range(N):
        t=n/FPS; c=bg(); glow(c,W/2,cy,820,GOLD,.08); paste(c,mk,(84,262)); d=ImageDraw.Draw(c)
        s1=fade(t,0.2,.6)*(1-fade(t,3.3,3.7)); s2=fade(t,3.7,4.1)*(1-fade(t,6.7,7.1)); s3=fade(t,7.1,7.5)*(1-fade(t,9.9,10.3)); s4=fade(t,10.3,10.8)
        # scene 1: face to face
        if s1>0:
            xa,xb=300,780
            for k in range(3):
                ph=((t*.9)+k/3)%1; r=40+ph*150; a=int(120*(1-ph)*s1)
                L=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(L).ellipse([W/2-r,cy-r,W/2+r,cy+r],outline=GOLD+(a,),width=4); c.alpha_composite(L)
            d=ImageDraw.Draw(c); L=Image.new('RGBA',c.size,(0,0,0,0)); dl=ImageDraw.Draw(L); dl.ellipse([xa-44,cy-44,xa+44,cy+44],fill=ASH+(int(255*s1),)); dl.ellipse([xb-44,cy-44,xb+44,cy+44],fill=GOLD+(int(255*s1),)); c.alpha_composite(L)
            caption(c,'Face to face.','talking, catching up',s1)
        # scene 2: side by side
        if s2>0:
            p=fade(t,4.1,5.0); xa=300+(0-0)*p; ya=cy-70*p; yb=cy+70*p; yy0=cy; 
            x_move=EO((t-4.6)/2.0)*380
            for k,(yy,col) in enumerate(((cy-70,ASH),(cy+70,GOLD))):
                x=300+x_move+(480-0)*0; y=cy+(yy-cy)*p
                for i in range(24):
                    tx=x-i*18; a=(1-i/24)*.7*s2
                    if tx>110: L=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(L).ellipse([tx-5,y-5,tx+5,y+5],fill=col+(int(255*a),)); c.alpha_composite(L)
                glow(c,x,y,80,col,.35*s2); L=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(L).ellipse([x-38,y-38,x+38,y+38],fill=col+(int(255*s2),)); c.alpha_composite(L)
            caption(c,'Side by side.','doing, making, dancing',s2)
        # scene 3: the third
        if s3>0:
            e=EO((t-7.2)/1.6); xl=540-210*(1-e*.45)-0; xr=540+210*(1-e*.45); r=190
            L=Image.new('RGBA',c.size,(0,0,0,0)); dl=ImageDraw.Draw(L); dl.ellipse([xl-r,cy-r,xl+r,cy+r],fill=GOLD+(int(36*s3),),outline=GOLD+(int(235*s3),),width=5); dl.ellipse([xr-r,cy-r,xr+r,cy+r],fill=ASH+(int(24*s3),),outline=ASH+(int(150*s3),),width=5)
            ml=Image.new('L',c.size,0); ImageDraw.Draw(ml).ellipse([xl-r,cy-r,xl+r,cy+r],fill=255); mr=Image.new('L',c.size,0); ImageDraw.Draw(mr).ellipse([xr-r,cy-r,xr+r,cy+r],fill=255)
            lens=Image.new('RGBA',c.size,GOLD+(0,)); lens.putalpha(ImageChops.multiply(ml,mr).point(lambda v:int(v*.55*s3))); L.alpha_composite(lens); glow(c,540,cy,200*e+30,GOLD,.45*s3*e); c.alpha_composite(L)
            caption(c,'The third.','shared stories',s3)
        # scene 4: end card
        if s4>0:
            glow(c,W/2,900,700,GOLD,.25*s4); lk=lockup(560); paste(c,lk,(W/2,760),'mm',s4); L=Image.new('RGBA',(W,260),(0,0,0,0)); dl=ImageDraw.Draw(L)
            for i,l in enumerate(('Know people','the other way.')): dl.text((W/2,40+i*104),l,font=bri(88,800),fill=ASH+(int(255*fade(t,10.6,11.2)),),anchor='mm')
            c.alpha_composite(L,(0,1130)); text(ImageDraw.Draw(c),(W/2,1400),'@kandelakulture',dm(34,700),mix(NIGHT,GOLD,fade(t,11.0,11.5)),'m')
        c.convert('RGB').save(f'{fd}/f{n:04d}.png')
    encode(fd,'/tmp/two.wav',BASE+'/two-ways-to-know-someone-12s.mp4',N); Image.open(f'{fd}/f{int(8.6*FPS):04d}.png').save(BASE+'/two-ways-poster.png'); print('twoways ok')
if __name__=='__main__':
    which=sys.argv[1] if len(sys.argv)>1 else 'both'
    if which in('light','both'): lighting()
    if which in('two','both'): twoways()
