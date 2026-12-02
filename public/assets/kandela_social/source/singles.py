import sys; sys.path.insert(0,'/mnt/user-data/outputs/kandela_social/source')
from sg import *
OUT='/mnt/user-data/outputs/kandela_social/instagram_feed'; W,H=1080,1350; M=84; MUT=mix(ASH,NIGHT,.28)
def top(c,tag=None):
    paste(c,mark(112,dots=False),(M,78)); d=ImageDraw.Draw(c)
    if tag: text(d,(W-M,100),tag.upper(),dm(24,700),GOLD,'r',track=5)
    return d
def slot(c,box,title,ratio,r=26):
    x0,y0,x1,y1=box; w,h=x1-x0,y1-y0; P=Image.new('RGBA',(w,h),DUSK+(255,)); glow(P,w*.72,h*.3,max(w,h)*.55,GOLD,.30); glow(P,w*.2,h*.7,max(w,h)*.35,DUSK2,.6)
    paste(P,fsprite(int(h*.42),DUSK2),(w*.2,h*.6),'mm'); paste(P,fsprite(int(h*.28),GOLD),(w*.74,h*.38),'mm',.6)
    d=ImageDraw.Draw(P); text(d,(24,h-46),f'PHOTO SLOT · {title.upper()} · {ratio}',dm(max(15,int(h*.026)),700),SMOKE,track=2)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w,h],radius=r,fill=255); P.putalpha(m); c.alpha_composite(P,(x0,y0))
def band(c,y0=1090,seed=5,p0=.1,p1=.9): river(c,-40,W+40,y0,H,p0,p1,seed=seed,gap=72)
# S1 gathering announcement
def s1():
    c=canvas(W,H); glow(c,900,200,420,GOLD,.14); d=top(c,'Gathering'); slot(c,(M,170,W-M,690),'Supper at dusk','3:2')
    d=ImageDraw.Draw(c); d.text((M,730),'14 NOV',font=bri(116,800),fill=GOLD); d.text((M,862),'Supper and a walk',font=bri(68,790),fill=ASH)
    para(d,M,962,'Saturday, 7 pm · Nairobi, exact place sent on RSVP\nBring a dish and shoes you can walk in · Step-free access',dm(30),MUT,912,1.45)
    pill(c,(M,1158),'RSVP on WhatsApp'); d=ImageDraw.Draw(c); text(d,(W-M,1206),'18+ · free for members',dm(26,600),SMOKE,'r'); save(c,f'{OUT}/singles/01-gathering-announcement.png')
# S2 quote
def s2():
    c=canvas(W,H); glow(c,W/2,H*.5,640,GOLD,.20); paste(c,fsprite(760,GOLD),(W/2,H*.5),'mm',.10); d=top(c)
    para(d,M,420,'Good company first.\nThe rest follows.',bri(106,800),ASH,912,1.04); text(d,(M,H-150),'Join the Kulture',dm(30,700),GOLD,track=1); paste(c,mark(120),(W-M,H-150),'rt'); save(c,f'{OUT}/singles/02-quote-good-company.png')
# S3 lab note template
def s3():
    c=canvas(W,H); d=top(c,'Lab note 01'); y=para(d,M,262,'What we tried, what we learned.',bri(84,790),ASH,912,1.03)+44; rows=(('We tried','[One sentence about what we ran.]'),('We learned','[One honest sentence, with a number if we have one.]'),('We’ll change','[What we will do differently.]')); rx=M+22; ys=[]
    for lab,ph in rows: ys.append(y); y=para(d,M+90,y+44,ph,dm(36),mix(ASH,NIGHT,.45),820,1.35)+64
    d.line([(rx,ys[0]+16),(rx,ys[-1]+16)],fill=DUSK2,width=6)
    for i,((lab,ph),yy) in enumerate(zip(rows,ys)):
        v=i/2; glow(c,rx,yy+16,56,GOLD,.15+.3*v); d=ImageDraw.Draw(c); d.ellipse([rx-20,yy-4,rx+20,yy+36],fill=mix(ASH,GOLD,v)); label(d,M+90,yy,lab)
    text(d,(M,H-132),'Honest results, including the ones that disappoint.',dm(28),MUT); river(c,-40,W+40,H-90,H+40,.1,.7,seed=8,gap=64); save(c,f'{OUT}/singles/03-lab-note-template.png')
# S4 same people different room
def s4():
    c=canvas(W,H); glow(c,W/2,700,520,GOLD,.10); d=top(c,'The series'); y=para(d,M,262,'Same people.\nDifferent room.',bri(92,800),ASH,912,1.02)+30; pw=(W-2*M-30)//2
    slot(c,(M,y,M+pw,y+560),'The floor','4:5'); slot(c,(M+pw+30,y,W-M,y+560),'The supper','4:5'); d=ImageDraw.Draw(c)
    d.ellipse([W/2-34,y+280-34,W/2+34,y+280+34],fill=GOLD); d.polygon([(W/2-8,y+280-14),(W/2+16,y+280),(W/2-8,y+280+14)],fill=NIGHT)
    label(d,M,y+590,'The floor',ASH,22); label(d,M+pw+30,y+590,'The supper',ASH,22); para(d,M,y+650,'Knowing someone on the floor is one thing. Knowing them across a table is another.',dm(30),MUT,912,1.4); save(c,f'{OUT}/singles/04-same-people-different-room.png')
# S5 lamplighters
def s5():
    c=canvas(W,H); glow(c,200,H-100,520,GOLD,.18); d=top(c,'Lamplighters'); y=para(d,M,262,'You don’t need to dance. You need to turn up.',bri(92,800),ASH,912,1.03)+34
    y=bullet_list(d,M,y,['Welcome and set up','Photography, with consent','Drivers, translators, first aiders'],dm(38),ASH,912,22); river(c,-40,W+40,1110,H,.1,.95,seed=9,gap=72); d=ImageDraw.Draw(c); text(d,(M,y+14),'Sign up on WhatsApp  ·  link in bio',dm(30,700),GOLD); save(c,f'{OUT}/singles/05-lamplighters-call.png')
# S6 skills that stay
def s6():
    c=canvas(W,H); d=top(c,'Skills that stay'); y=para(d,M,262,'Fun that leaves something behind.',bri(88,790),ASH,912,1.02)+26; cw=(W-2*M-24)//2; ch=262
    items=[('01','Say it calmly','Crisis communication and de-escalation'),('02','Hold the circle','Peer support circles. Peer support, not therapy.'),('03','Decide together','Decision-making and scenario mapping'),('04','Save a life','First aid with accredited providers')]
    for i,(n,t,s) in enumerate(items):
        x=M+(i%2)*(cw+24); yy=y+(i//2)*(ch+24); d.rounded_rectangle([x,yy,x+cw,yy+ch],radius=26,fill=DUSK,outline=DUSK2,width=2)
        d.text((x+30,yy+22),n,font=bri(46,800),fill=GOLD); d.text((x+30,yy+96),t,font=bri(36,760),fill=ASH); para(d,x+30,yy+148,s,dm(24),MUT,cw-60,1.3)
    text(d,(M,y+2*ch+60),'Anything risky is taught only by accredited providers.',dm(26),MUT); save(c,f'{OUT}/singles/06-skills-that-stay.png')
# S7 photo frame
def s7():
    c=canvas(W,H); slot(c,(0,0,W,H),'Moment','4:5',r=0); d=ImageDraw.Draw(c); g=Image.new('RGBA',(W,420),(0,0,0,0)); gd=np.zeros((420,W,4),np.uint8); gd[...,:3]=NIGHT; gd[...,3]=(np.linspace(0,235,420)[:,None]*np.ones((1,W))).astype(np.uint8); c.alpha_composite(Image.fromarray(gd,'RGBA'),(0,H-420))
    paste(c,mark(112,dots=False),(M,78)); d=ImageDraw.Draw(c); text(d,(W-M,100),'MOMENTS',dm(24,700),GOLD,'r',track=5)
    para(d,M,H-250,'[Caption: what is happening, in one honest line.]',bri(48,740),ASH,912,1.12); text(d,(M,H-96),'Photo: [credit]  ·  shared with consent',dm(24),MUT); save(c,f'{OUT}/singles/07-photo-frame-template.png')
# S8 what happens at a gathering
def s8():
    c=canvas(W,H); d=top(c,'First time?'); y=para(d,M,262,'What happens at a gathering.',bri(88,790),ASH,912,1.02)+26
    for n,t,s in (('01','You come.','A few people you may already know, and a host who looks after the room.'),('02','You do something side by side.','Cook, walk, build, help out. The task does the talking.'),('03','You leave knowing someone better.','Easy company, new things in common, no pressure.')):
        d.line([(M,y),(W-M,y)],fill=GOLD,width=3); d.text((M,y+16),n,font=bri(56,800),fill=GOLD); d.text((M+130,y+20),t,font=bri(38,760),fill=ASH); y=para(d,M+130,y+74,s,dm(28),MUT,780,1.3)+22
    river(c,-40,W+40,1120,H,.1,.9,seed=12,gap=72); save(c,f'{OUT}/singles/08-what-happens.png')
for f in (s1,s2,s3,s4,s5,s6,s7,s8): f()
print('singles ok')
