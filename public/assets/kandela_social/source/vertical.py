import sys; sys.path.insert(0,'/mnt/user-data/outputs/kandela_social/source')
from sg import *
BASE='/mnt/user-data/outputs/kandela_social'; W,H=1080,1920; X0,X1=84,940; MUT=mix(ASH,NIGHT,.28)
def band(c,y0=1560,seed=5,p0=.1,p1=.95): river(c,-40,W+40,y0,H+40,p0,p1,seed=seed,gap=74)
def top(c): paste(c,mark(112,dots=False),(X0,262))
# ---------------- Stories
def textbox_h(d,t,f,maxw,lh): return len(wrap(d,t,f,maxw))*int(f.size*lh)
def glyph_f2f(c,cx,cy):
    d=ImageDraw.Draw(c); ar=mix(ASH,NIGHT,.45); d.ellipse([cx-70-20,cy-20,cx-70+20,cy+20],fill=ASH); d.ellipse([cx+70-20,cy-20,cx+70+20,cy+20],fill=GOLD)
    for s_ in (-1,1): d.polygon([(cx+s_*26,cy-10),(cx+s_*50,cy),(cx+s_*26,cy+10)],fill=ar)
def glyph_sbs(c,cx,cy):
    d=ImageDraw.Draw(c); ar=mix(ASH,NIGHT,.45)
    for k,dy in enumerate((-22,22)): d.ellipse([cx-80-17,cy+dy-17,cx-80+17,cy+dy+17],fill=ASH if k==0 else GOLD); d.line([(cx-50,cy+dy),(cx+60,cy+dy)],fill=ar,width=5); d.polygon([(cx+56,cy+dy-11),(cx+82,cy+dy),(cx+56,cy+dy+11)],fill=ar)
def arch(c,box,title):
    x0,y0,x1,y1=box; w,h=x1-x0,y1-y0; P=Image.new('RGBA',(w,h),DUSK+(255,)); glow(P,w*.7,h*.35,max(w,h)*.6,GOLD,.30); paste(P,fsprite(int(h*.45),DUSK2),(w*.22,h*.62),'mm'); paste(P,fsprite(int(h*.3),GOLD),(w*.72,h*.42),'mm',.6)
    d=ImageDraw.Draw(P); text(d,(28,h-48),'PHOTO SLOT · '+title.upper()+' · ARCH',dm(18,700),SMOKE,track=2)
    m=Image.new('L',(w,h),0); dm_=ImageDraw.Draw(m); dm_.rounded_rectangle([0,0,w,h],radius=28,fill=255); dm_.pieslice([0,0,w,w],180,360,fill=255); dm_.rectangle([0,w/2,w,h-28],fill=255); m2=Image.new('L',(w,h),0); ImageDraw.Draw(m2).rounded_rectangle([0,0,w,h],radius=28,fill=255)
    # arch: semicircle top, rounded bottom
    ma=Image.new('L',(w,h),0); dd=ImageDraw.Draw(ma); dd.ellipse([0,0,w,w],fill=255); dd.rounded_rectangle([0,w//2,w,h],radius=28,fill=255); P.putalpha(ma); c.alpha_composite(P,(x0,y0))
def st1():
    c=canvas(W,H); glow(c,W*.7,900,620,GOLD,.14); top(c); d=ImageDraw.Draw(c); label(d,X0,470,'This Saturday · 7 pm'); y=para(d,X0,526,'Supper and a walk',bri(112,800),ASH,860,1.0)
    arch(c,(X0,y+40,X1,y+40+640),'Supper at dusk'); d=ImageDraw.Draw(c); y2=y+40+640+34
    para(d,X0,y2,'Nairobi · exact place sent on RSVP',dm(32),MUT,840,1.4); pill(c,(X0,y2+66),'RSVP on WhatsApp',size=38,h=104); band(c,1640,p1=.9); save(c,BASE+'/stories_reels/story-01-rsvp.png')
def st2():
    c=canvas(W,H); top(c); d=ImageDraw.Draw(c); label(d,X0,470,'Quick question'); f=bri(100,800); y=para(d,X0,526,'How do your people know each other?',f,ASH,860,1.02)
    cy=y+60+185; 
    for cx,t,col,g in ((290,'Face to face',GOLD,glyph_f2f),(790,'Side by side',ASH,glyph_sbs)):
        glow(c,cx,cy,330,col,.10); L=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(L).ellipse([cx-185,cy-185,cx+185,cy+185],fill=col+(30,),outline=col+(235,),width=5); c.alpha_composite(L); g(c,cx,cy-46); d=ImageDraw.Draw(c); text(d,(cx,cy+54),t,bri(38,740),ASH,'m')
    d=ImageDraw.Draw(c); text(d,(W/2,cy+185+54),'vote below',dm(26,600),SMOKE,'m',track=4); band(c,1660,p1=.8); save(c,BASE+'/stories_reels/story-02-poll-background.png')
def st3():
    c=canvas(W,H); glow(c,900,1100,520,GOLD,.10); top(c); d=ImageDraw.Draw(c); label(d,X0,470,'First time?'); y=para(d,X0,526,'Your first gathering.',bri(112,800),ASH,860,1.0)+54
    steps=['A few people, and a host who looks after the room.','Something to do side by side.','Leave whenever you like.']; rail_x=X0+22; ys=[]
    for i,t in enumerate(steps): ys.append(y); y=max(y+30+textbox_h(d,t,dm(38),700,1.3),y+120)+34
    d.line([(rail_x,ys[0]+30),(rail_x,ys[-1]+30)],fill=DUSK2,width=6)
    for i,(yy,t) in enumerate(zip(ys,steps)):
        v=i/2; glow(c,rail_x,yy+30,60,GOLD,.15+.3*v); d=ImageDraw.Draw(c); d.ellipse([rail_x-22,yy+8,rail_x+22,yy+52],fill=mix(ASH,GOLD,v)); para(d,X0+90,yy,t,dm(38),ASH,760,1.3)
    band(c,1640,p1=.85); save(c,BASE+'/stories_reels/story-03-first-time.png')
def st4():
    c=canvas(W,H); glow(c,W/2,900,760,GOLD,.20); paste(c,fsprite(900,GOLD),(W/2,900),'mm',.12); top(c); d=ImageDraw.Draw(c); para(d,X0,640,'Light is meant to be passed on.',bri(118,800),ASH,860,1.02); text(d,(X0,1340),'Join the Kulture',dm(34,700),GOLD,track=1); save(c,BASE+'/stories_reels/story-04-quote.png')
def st5():
    c=canvas(W,H); glow(c,200,1500,600,GOLD,.18); top(c); d=ImageDraw.Draw(c); label(d,X0,500,'Lamplighters wanted'); y=para(d,X0,560,'You don’t need to dance. You need to turn up.',bri(100,800),ASH,860,1.02)+30
    y=bullet_list(d,X0,y,['Welcome and set up','Photography, with consent','Drivers, translators, first aiders'],dm(38),ASH,840,22); pill(c,(X0,y+20),'Sign up on WhatsApp',size=38,h=108); band(c,1640,p1=.95,seed=9); save(c,BASE+'/stories_reels/story-05-lamplighters.png')
# ---------------- TikTok covers (title in the central safe area)
def grid_dots(c,cx,cy,lit):
    for r in range(3):
        for k in range(9):
            x=cx-4*72+k*72; y=cy+(r-1)*72; v=lit(k,r)
            if v>.5: glow(c,x,y,44,GOLD,.30*v)
            ImageDraw.Draw(c).ellipse([x-17,y-17,x+17,y+17],fill=mix(DUSK2,GOLD,v))
def trace(c,x0,x1,cy,off,col,ph,n=34):
    for i in range(n):
        t=i/(n-1); x=x0+(x1-x0)*t; y=cy+off+34*math.sin(t*5.2+ph)*(0.5+0.5*t); a=.18+.82*t; r=5+7*t
        if i==n-1: glow(c,x,y,70,col,.45); r=15
        L=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(L).ellipse([x-r,y-r,x+r,y+r],fill=col+(int(255*a),)); c.alpha_composite(L)
def dev_sbs(c): trace(c,110,970,520,-34,ASH,0.0); trace(c,110,970,520,34,GOLD,0.35)
def dev_keeper(c): paste(c,mark(300,dots=True),(W/2,520),'mm')
def dev_lab(c): grid_dots(c,W/2,520,lambda k,r:max(0,min(1,(k-2+r*.5)/6)))
def dev_light(c): grid_dots(c,W/2,520,lambda k,r:1.0 if (k==4 and r==1) else (.55 if abs(k-4)+abs(r-1)==1 else 0.0))
def cover(name,title,sub,ep,device):
    c=canvas(W,H); glow(c,W/2,900,640,GOLD,.13); top(c); device(c); d=ImageDraw.Draw(c)
    f=bri(132 if len(title)<=12 else 118,800); lines=wrap(d,title.upper(),f,860); lh=int(f.size*.98); block=46+34+len(lines)*lh+40+40; y=700
    text(d,(W/2,y),f'EP {ep:02d}',bri(46,800),GOLD,'m',track=6); y+=100
    for l in lines: text(d,(W/2,y),l,f,ASH,'m'); y+=lh
    text(d,(W/2,y+18),sub,dm(38),MUT,'m'); band(c,1620,seed=sum(map(ord,name))%97,p1=.9); save(c,f'{BASE}/tiktok/cover-{name}.png')
for n,t,s_,e,dv in (('side-by-side','Side by side','hands, tasks, people',1,dev_sbs),('keeper-notes','Keeper notes','how to host a room',1,dev_keeper),('lab-notes','Lab notes','what we tried, what we learned',1,dev_lab),('the-lighting','The Lighting','one flame, passed on',1,dev_light)): cover(n,t,s_,e,dv)
# ---------------- Profile: avatars + highlight covers
def avatar(name,bg,ash,gold):
    c=canvas(1080,1080,bg); glow(c,540,540,520,gold,.18 if bg==NIGHT else .12); paste(c,mark(560,ash=ash,gold=gold,dots=False),(540,540),'mm'); save(c,f'{BASE}/profile/{name}.png',final=(bg==NIGHT))
avatar('avatar-night',NIGHT,ASH,GOLD); avatar('avatar-ash',ASH,NIGHT,DEEP)
def ring(c,cx,cy,r=330):
    L=Image.new('RGBA',c.size,(0,0,0,0)); dl=ImageDraw.Draw(L); dl.ellipse([cx-r,cy-r,cx+r,cy+r],fill=DUSK+(255,),outline=DUSK2+(255,),width=6); c.alpha_composite(L)
def stroke(d,pts,w=16,col=GOLD,closed=True):
    pts=list(pts)+([pts[0]] if closed else []); d.line(pts,fill=col,width=w,joint='curve')
    for p in pts: d.ellipse([p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2],fill=col)
def rrect(d,box,r,w=16,col=GOLD): d.rounded_rectangle(box,radius=r,outline=col,width=w)
def g_join(c,cx,cy): paste(c,flame(300,GOLD),(cx,cy),'mm')
def g_method(c,cx,cy):
    L=Image.new('RGBA',c.size,(0,0,0,0)); dl=ImageDraw.Draw(L); dl.ellipse([cx-80-120,cy-120,cx-80+120,cy+120],outline=GOLD+(255,),width=14); dl.ellipse([cx+80-120,cy-120,cx+80+120,cy+120],outline=ASH+(255,),width=14); c.alpha_composite(L); glow(c,cx,cy,90,GOLD,.35)
def g_gather(c,cx,cy):
    d=ImageDraw.Draw(c); rrect(d,(cx-150,cy-120,cx+150,cy+140),30); d.line([(cx-150,cy-40),(cx+150,cy-40)],fill=GOLD,width=14)
    for x in (cx-70,cx+70): d.line([(x,cy-160),(x,cy-100)],fill=GOLD,width=16)
    for i in range(3):
        for j in range(2): d.ellipse([cx-90+i*90-12,cy+10+j*70-12,cx-90+i*90+12,cy+10+j*70+12],fill=ASH if (i+j)%2 else GOLD)
def g_moments(c,cx,cy): d=ImageDraw.Draw(c); rrect(d,(cx-160,cy-100,cx+160,cy+120),34); d.ellipse([cx-62,cy-42,cx+62,cy+82],outline=ASH,width=14); d.line([(cx-60,cy-130),(cx-10,cy-130)],fill=GOLD,width=16); d.ellipse([cx+100-9,cy-60-9,cx+100+9,cy-60+9],fill=GOLD)
def g_lab(c,cx,cy):
    d=ImageDraw.Draw(c); rrect(d,(cx-130,cy-160,cx+130,cy+160),28)
    for i,w in enumerate((170,170,110)): d.line([(cx-85,cy-70+i*70),(cx-85+w,cy-70+i*70)],fill=ASH if i<2 else GOLD,width=14)
def g_safety(c,cx,cy):
    d=ImageDraw.Draw(c); pts=[(cx-130,cy-140),(cx+130,cy-140),(cx+130,cy-10)]
    for i in range(1,13): t=i/12; pts.append(((1-t)**2*(cx+130)+2*(1-t)*t*(cx+110)+t*t*cx,(1-t)**2*(cy-10)+2*(1-t)*t*(cy+110)+t*t*(cy+170)))
    for i in range(1,13): t=i/12; pts.append(((1-t)**2*cx+2*(1-t)*t*(cx-110)+t*t*(cx-130),(1-t)**2*(cy+170)+2*(1-t)*t*(cy+110)+t*t*(cy-10)))
    stroke(d,pts,16); paste(c,flame(150,GOLD),(cx,cy),'mm')
def g_skills(c,cx,cy):
    d=ImageDraw.Draw(c)
    for i,(h,col) in enumerate(((120,ASH),(200,ASH),(290,GOLD))): x=cx-130+i*100; d.rounded_rectangle([x-34,cy+140-h,x+34,cy+140],radius=18,fill=col)
for name,g in (('join',g_join),('method',g_method),('gatherings',g_gather),('moments',g_moments),('lab-notes',g_lab),('safety',g_safety),('skills',g_skills)):
    c=canvas(W,H); glow(c,540,960,520,GOLD,.14); ring(c,540,960); g(c,540,960); save(c,f'{BASE}/profile/highlight-{name}.png')
for f in (st1,st2,st3,st4,st5): f()
print('vertical ok')
