import sys; sys.path.insert(0,'/mnt/user-data/outputs/kandela_social/source')
from sg import *
OUT='/mnt/user-data/outputs/kandela_social/instagram_feed'; W,H=1080,1350; M=84; MUT=mix(ASH,NIGHT,.28); BAND=1050
def header(c,i=None,n=None,swipe=False):
    paste(c,mark(112,dots=False),(M,78)); d=ImageDraw.Draw(c)
    if swipe: text(d,(W-M,100),'SWIPE  →',dm(24,700),GOLD,'r',track=5)
    elif i: text(d,(W-M,100),f'{i:02d} / {n:02d}',dm(24,600),SMOKE,'r',track=3)
    return d
def venn(c,cx,cy,r,dist,lens=False):
    xl,xr=cx-dist/2,cx+dist/2; L=Image.new('RGBA',c.size,(0,0,0,0)); dl=ImageDraw.Draw(L)
    dl.ellipse([xl-r,cy-r,xl+r,cy+r],fill=GOLD+(38,),outline=GOLD+(255,),width=5); dl.ellipse([xr-r,cy-r,xr+r,cy+r],fill=ASH+(24,),outline=ASH+(150,),width=5)
    if lens:
        ml=Image.new('L',c.size,0); ImageDraw.Draw(ml).ellipse([xl-r,cy-r,xl+r,cy+r],fill=255); mr=Image.new('L',c.size,0); ImageDraw.Draw(mr).ellipse([xr-r,cy-r,xr+r,cy+r],fill=255)
        lensl=Image.new('RGBA',c.size,GOLD+(0,)); lensl.putalpha(ImageChops.multiply(ml,mr).point(lambda v:int(v*.5))); L.alpha_composite(lensl); glow(c,cx,cy,r*.95,GOLD,.28)
    c.alpha_composite(L); d=ImageDraw.Draw(c)
    if lens:
        text(d,(cx-r,cy-18),'Face to face',bri(30,720),ASH,'m'); text(d,(cx+r,cy-18),'Side by side',bri(30,720),ASH,'m'); text(d,(cx,cy-18),'The third',bri(28,790),GOLD,'m')
    else:
        text(d,(xl,cy-22),'Face to face',bri(36,720),ASH,'m'); text(d,(xl,cy+24),'talking, catching up',dm(22),MUT,'m')
        text(d,(xr,cy-22),'Side by side',bri(36,720),ASH,'m'); text(d,(xr,cy+24),'doing, making, dancing',dm(22),MUT,'m')
def duo(c,cx,cy,mode):
    d=ImageDraw.Draw(c); ar=mix(ASH,NIGHT,.45)
    if mode=='f2f':
        d.ellipse([cx-170-32,cy-32,cx-170+32,cy+32],fill=ASH); d.ellipse([cx+170-32,cy-32,cx+170+32,cy+32],fill=GOLD)
        for s in (-1,1): d.polygon([(cx+s*40,cy-16),(cx+s*88,cy),(cx+s*40,cy+16)],fill=ar)
    else:
        for k,dy in enumerate((-40,40)):
            d.ellipse([cx-170-30,cy+dy-30,cx-170+30,cy+dy+30],fill=ASH if k==0 else GOLD); d.line([(cx-120,cy+dy),(cx+150,cy+dy)],fill=ar,width=6); d.polygon([(cx+146,cy+dy-16),(cx+190,cy+dy),(cx+146,cy+dy+16)],fill=ar)
def pano(n,seed):
    P=Image.new('RGBA',(W*n,H),(0,0,0,0))
    for k in range(n): glow(P,k*W+(.2 if k%2==0 else .8)*W,H-110,520,GOLD,.06+.22*k/max(1,n-1))
    river(P,-40,W*n+40,BAND,H,.05,1.0,seed=seed,gap=72); return P
def carousel(name,n,seed,builders):
    P=pano(n,seed)
    for k,b in enumerate(builders):
        c=canvas(W,H); c.alpha_composite(P.crop((k*W,0,(k+1)*W,H))); d=header(c,k+1,n,swipe=(k==0)); b(c,d); save(c,f'{OUT}/{name}/slide-{k+1:02d}.png')
def head(d,lab,t,size=88,y=262):
    label(d,M,y,lab); return para(d,M,y+56,t,bri(size,790),ASH,920,1.02)
# ---- Carousel A
def a1(c,d): label(d,M,262,'The Kandela method'); y=para(d,M,318,'Know people the other way.',bri(128,800),ASH,920,1.0); para(d,M,y+26,'Face to face, or side by side. Most groups only get one.',dm(40),MUT,820,1.4)
def a2(c,d): y=head(d,'Two ways to know someone','Most groups only get one.',92); y=para(d,M,y+14,'Talking and doing are different ways of knowing someone.',dm(34),MUT,880,1.4); venn(c,W/2,y+50+172,172,2*172+34)
def a3(c,d): y=head(d,'If you only ever talk','We organise something side by side.',80); duo(c,W/2+60,y+110,'sbs'); d=ImageDraw.Draw(c); bullet_list(d,M,y+200,['A build day for a community space','Cooking for forty, together','A walk with a purpose','A day of volunteering'],dm(36),ASH,900,18)
def a4(c,d): y=head(d,'If you only ever work or dance together','We make time face to face.',80); duo(c,W/2+60,y+110,'f2f'); d=ImageDraw.Draw(c); bullet_list(d,M,y+200,['A long table with no agenda','A slow evening of stories','A walk and talk in pairs','A quiet supper after a hard week'],dm(36),ASH,900,18)
def a5(c,d): y=head(d,'The third context','What you do together becomes something new.',80); venn(c,W/2,y+44+200,200,210,lens=True); para(d,M,y+44+2*200+22,'A story, a joke, a shared effort that belongs to your group.',dm(30),MUT,900,1.3)
def a6(c,d):
    y=head(d,'Where we begin','Dance is where we begin.',100); y=para(d,M,y+16,'Dance communities already share deep trust, so adding the other context is the easiest first step. The method works for any group.',dm(34),MUT,880,1.4); x,yy=M,y+30
    for t in ['Teams','Studios','Congregations','Estates','Alumni','Friends']:
        f=dm(32,600); w=int(d.textlength(t,font=f))+56
        if x+w>W-M: x=M; yy+=82
        d.rounded_rectangle([x,yy,x+w,yy+64],radius=32,outline=GOLD,width=3); d.text((x+w/2,yy+32),t,font=f,fill=ASH,anchor='mm'); x+=w+16
def a7(c,d):
    y=head(d,'Come and try it','Good company first. The rest follows.',96); y=para(d,M,y+16,'Gatherings are small, side by side and open to anyone 18 and over.',dm(34),MUT,860,1.4); pill(c,(M,y+30),'RSVP on WhatsApp'); d=ImageDraw.Draw(c); text(d,(M,y+160),'@kandelakulture  ·  link in bio',dm(30,600),GOLD)
carousel('carousel-method',7,3,[a1,a2,a3,a4,a5,a6,a7])
# ---- Carousel B
def b1(c,d): label(d,M,262,'For teams'); y=para(d,M,318,'Not an away-day.\nA rhythm.',bri(128,800),ASH,920,1.0); para(d,M,y+26,'Team building as a way of life.',dm(42),MUT,820,1.4)
def b2(c,d):
    y=head(d,'How it works','Alternate the two contexts.',88); ms=['Jan','Feb','Mar','Apr','May','Jun']; ks=['Side by','Face to']*3; ks2=['side','face']*3; x0,x1=M+60,W-M-60; cy=y+90
    d.line([(x0,cy),(x1,cy)],fill=mix(ASH,NIGHT,.6),width=4)
    for i,m in enumerate(ms):
        x=x0+i*(x1-x0)/5; v=i/5; glow(c,x,cy,46+40*v,GOLD,.15+.3*v); d=ImageDraw.Draw(c); d.ellipse([x-24,cy-24,x+24,cy+24],fill=mix(ASH,GOLD,v)); text(d,(x,cy+44),m,dm(28,700),ASH,'m'); text(d,(x,cy+84),ks[i],dm(21),MUT,'m'); text(d,(x,cy+110),ks2[i],dm(21),MUT,'m')
    para(d,M,cy+190,'Each experience adds to what the group shares. By June the third context belongs to everyone.',dm(34),MUT,880,1.4)
def b3(c,d):
    y=head(d,'What your team gets','A rhythm that lasts.',92)+20
    for n,t in (('01','A calendar that alternates the two contexts, month by month.'),('02','Trained hosts who look after the room.'),('03','Honest before-and-after reporting on how your people connect.')):
        d.text((M,y),n,font=bri(60,800),fill=GOLD); y2=para(d,M+130,y+4,t,dm(34),ASH,800,1.3); y=max(y+100,y2)+20
def b4(c,d): y=head(d,'Skills that stay','Fun that leaves something behind.',88)+10; bullet_list(d,M,y,['Crisis communication and de-escalation','Peer support circles','Decision-making and scenario mapping','First aid, with accredited providers'],dm(36),ASH,900,20)
def b5(c,d):
    y=head(d,'Start small','Time, not a big budget.',100); y=para(d,M,y+16,'Small and regular beats big and rare. Tell us how your people meet today, and we’ll suggest the first context.',dm(34),MUT,860,1.4); pill(c,(M,y+30),'Start a conversation'); d=ImageDraw.Draw(c); text(d,(M,y+160),'@kandelakulture  ·  message us on WhatsApp',dm(30,600),GOLD)
carousel('carousel-teams',5,11,[b1,b2,b3,b4,b5])
print('carousels ok')
