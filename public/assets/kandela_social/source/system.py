import sys; sys.path.insert(0,'/mnt/user-data/outputs/kandela_social/source')
from sg import *
B='/mnt/user-data/outputs/kandela_social/'; FW=2400; M=100; MUT=mix(ASH,NIGHT,.28)
c=canvas(FW,4700); d=ImageDraw.Draw(c)
paste(c,mark(120,dots=False),(M,80)); label(d,M+170,92,'Kandela Kulture',GOLD,24); d.text((M+170,128),'Social visual system',font=bri(76,800),fill=ASH)
text(d,(FW-M,110),'Instagram + TikTok · v1',dm(26,600),SMOKE,'r',track=3)
def sec(y,t,sub=None):
    d.line([(M,y),(FW-M,y)],fill=DUSK2,width=3); label(d,M,y+26,t,GOLD,22)
    if sub: para(d,M,y+66,sub,dm(28),MUT,1400,1.35)
# ---------- A: safe zones
y=290; sec(y,'1. Safe zones','Keep text and faces inside the green area. Platform sources disagree on exact UI sizes, so these are deliberately conservative. Check in the app before posting.')
def diagram(x,y,w,h,kind):
    s=w/1080; d.rectangle([x,y,x+w,y+h],fill=NIGHT,outline=DUSK2,width=3)
    L=Image.new('RGBA',(w,h),(0,0,0,0)); dl=ImageDraw.Draw(L)
    if kind=='feed':
        dl.rectangle([70*s,70*s,(1080-70)*s,(1350-70)*s],fill=(120,200,140,60),outline=(120,200,140,230),width=3)
        gx=(1080-1013)/2*s; dl.rectangle([gx,0,w-gx,h],outline=(255,186,60,220),width=3)
    else:
        dl.rectangle([0,0,w,250*s],fill=(196,98,45,90)); dl.rectangle([0,1440*s,w,h],fill=(196,98,45,90)); dl.rectangle([940*s,250*s,w,1440*s],fill=(196,98,45,90)); dl.rectangle([0,250*s,70*s,1440*s],fill=(196,98,45,90))
        dl.rectangle([70*s,250*s,940*s,1440*s],outline=(120,200,140,230),width=3,fill=(120,200,140,45))
    c.alpha_composite(L,(x,y))
diagram(M,y+170,460,575,'feed'); d.text((M+500,y+190),'Feed, 4:5',font=bri(42,780),fill=ASH)
para(d,M+500,y+250,'1080 × 1350 px.\nKeep key content 70 px from every edge.\nThe profile grid shows a 3:4 centre crop (gold line), so nothing important lives in the outer 33 px each side.',dm(26),MUT,520,1.4)
diagram(M+1100,y+170,324,576,'story'); d.text((M+1470,y+190),'Stories, Reels, TikTok, 9:16',font=bri(42,780),fill=ASH)
para(d,M+1470,y+250,'1080 × 1920 px.\nGreen: x 70–940, y 250–1440.\nOrange: top 250 px, bottom 480 px and right 140 px are covered by buttons, captions and the reply bar. Decoration may live there. Text may not.',dm(26),MUT,640,1.4)
# ---------- B: grid + palette + type
y=1150; sec(y,'2. Grid rhythm','Alternate three kinds of post so the grid reads as one hand: an explainer (type-led), a human moment (photo-led) and a light moment (pattern or flame).')
fe=B+'instagram_feed/'; tiles=[fe+'carousel-method/slide-01.jpg',fe+'singles/04-same-people-different-room.jpg',fe+'singles/02-quote-good-company.jpg',fe+'singles/01-gathering-announcement.jpg',fe+'carousel-teams/slide-01.jpg',fe+'singles/07-photo-frame-template.jpg',fe+'singles/06-skills-that-stay.jpg',fe+'singles/05-lamplighters-call.jpg',fe+'carousel-method/slide-05.jpg']
tw_,th_=300,400; gx0,gy0=M,y+170
for i,f in enumerate(tiles):
    im=Image.open(f).convert('RGB'); crop=im.crop((33,0,1080-34,1350)).resize((tw_,th_),Image.LANCZOS); c.alpha_composite(crop.convert('RGBA'),(gx0+(i%3)*(tw_+8),gy0+(i//3)*(th_+8)))
kinds=['explainer','human','light','human','explainer','human','explainer','human','light']
for i,k in enumerate(kinds): text(d,(gx0+(i%3)*(tw_+8)+14,gy0+(i//3)*(th_+8)+th_-34),k.upper(),dm(15,700),GOLD if k=='light' else ASH,track=2)
px=M+1020; d.text((px,y+170),'Palette',font=bri(42,780),fill=ASH)
sw=[('Night','#060E1E',NIGHT),('Dusk','#12233F',DUSK),('Ash','#F0EDE7',ASH),('Ember','#C4622D',EMBER),('Candle Gold','#FFBA3C',GOLD),('Sand','#D8CFC0',SAND),('Smoke','#8F877C',SMOKE),('Deep Gold','#B87A00',DEEP)]
for i,(n,h,col) in enumerate(sw):
    x=px+(i%4)*290; yy=y+240+(i//4)*170; d.rounded_rectangle([x,yy,x+262,yy+96],radius=16,fill=col,outline=DUSK2,width=2); text(d,(x,yy+108),n,dm(24,700),ASH); text(d,(x,yy+138),h,dm(21),MUT)
d.text((px,y+600),'Type',font=bri(42,780),fill=ASH); d.text((px,y+664),'Headlines  Bricolage Grotesque 800',font=bri(40,800),fill=ASH); d.text((px,y+724),'Text and captions  DM Sans 400–700',font=dm(36),fill=MUT)
para(d,px,y+784,'Headlines in sentence case. Labels in tracked capitals. One gold moment per frame. Gold buttons take Night text. Never put a filter or outline on type.',dm(26),MUT,1180,1.4)
# ---------- C: pillar map
y=2620; sec(y,'3. What each visual is for','Every asset carries one pillar and one purpose: invite, explain, show or thank.')
rows=[('Pillar','Asset','Platform','Purpose','Watch'),
('The method','Carousel: Know people the other way · Video: Two ways to know someone · Story poll','Instagram, TikTok, Stories','Explain the idea in a form people forward','Saves and shares'),
('Light','The Lighting loop · Quote post · Quote story','Reels, TikTok, Stories','The signature ritual and the look of the brand','Completion rate, saves'),
('Side by side','Gathering announcement · Same people, different room · Photo frame · Cover: Side by side','Feed, Stories, TikTok','Show real moments and invite people in (faces away unless consent)','RSVPs from social'),
('Teams and skills','Carousel: Not an away-day · Skills that stay · Lamplighters call','Feed, LinkedIn, Stories','Reach companies and volunteers','Enquiries, sign-ups'),
('People and craft','Cover: Keeper notes · Photo frame · What happens at a gathering','TikTok, Feed','Recruit hosts and calm first-timers','Keeper applications'),
('Lab notes','Lab note template · Cover: Lab notes','Feed, LinkedIn','Be honest about what we tried and learned','Replies, partner enquiries')]
cw=[250,820,380,520,230]; ty=y+170
for r,row in enumerate(rows):
    x=M; hmax=0
    for i,cell in enumerate(row):
        f=dm(22,700) if r==0 else dm(23); col=GOLD if r==0 else (ASH if i==0 else MUT); yy=para(d,x+12,ty+14,cell,f,col,cw[i]-24,1.3); hmax=max(hmax,yy-ty); x+=cw[i]
    d.line([(M,ty+hmax+12),(M+sum(cw),ty+hmax+12)],fill=DUSK2,width=2); ty+=hmax+24
# ---------- D: rules + rhythm
y=ty+60; sec(y,'4. Rules and rhythm')
dos=['Light first: a dark field with one point of gold.','Faces turned away unless consent covers that post.','Captions on every video, alt text on every image.','Plain, warm, dry. No urgency, no countdowns.','One gold moment per frame; the flame band is the horizon.','Move conversations to WhatsApp.']
d.text((M,y+80),'Do',font=bri(40,780),fill=GOLD); yy=y+140
for t in dos: d.ellipse([M,yy+10,M+14,yy+24],fill=GOLD); yy=para(d,M+34,yy,t,dm(26),ASH,980,1.3)+12
dont=['Filters, outlines or glows on type.','Stock photography or AI-generated people.','Tagging members in promotions.','Text inside the orange zones.','More than one pattern per post.','Claims we can’t back up.']
d.text((M+1150,y+80),'Don’t',font=bri(40,780),fill=EMBER); yy=y+140
for t in dont: d.ellipse([M+1150,yy+10,M+1164,yy+24],fill=EMBER); yy=para(d,M+1184,yy,t,dm(26),ASH,960,1.3)+12
y=max(yy,y+560)+30; d.line([(M,y),(FW-M,y)],fill=DUSK2,width=2); d.text((M,y+24),'A weekly rhythm to start with',font=bri(40,780),fill=ASH); yy=y+100
for k,(day,t) in enumerate((('Mon','Explainer: a carousel or the two-ways video'),('Wed','Human: a gathering announcement or a photo frame'),('Fri','Light: the Lighting loop or a quote'),('Daily','Stories: RSVP, first time, poll'),('Twice a week','TikTok: a series cover plus a short video'))):
    d.rounded_rectangle([M+(k%3)*740,yy+(k//3)*130,M+(k%3)*740+680,yy+(k//3)*130+106],radius=18,fill=DUSK,outline=DUSK2,width=2); text(d,(M+(k%3)*740+24,yy+(k//3)*130+16),day.upper(),dm(21,700),GOLD,track=3); para(d,M+(k%3)*740+24,yy+(k//3)*130+50,t,dm(24),ASH,630,1.25)
H_=yy+2*130+60; c=c.crop((0,0,FW,H_)); save(c,B+'system/SOCIAL_VISUAL_SYSTEM.jpg'); print('system ok',c.size)
