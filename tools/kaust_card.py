import sys
from PIL import Image, ImageDraw, ImageFont
L="/usr/share/fonts/truetype/liberation/"
def F(n,s): return ImageFont.truetype(L+n,s)
BG=(11,28,64); GOLD=(200,168,107); BODY=(214,224,240); WHITE=(255,255,255); URL=(150,170,210); FOOT=(130,148,188)
def rich(d,x,y,segs,size,maxw,lh):
    reg,bold=F("LiberationSans-Regular.ttf",size),F("LiberationSans-Bold.ttf",size)
    words=[]; prev_space=True
    for t,b in segs:
        parts=t.split(" ")
        for i,w in enumerate(parts):
            if w=="": continue
            glue = (i==0) and not prev_space
            words.append((w,b,glue))
        prev_space=t.endswith(" ")
    cx=x
    for j,(w,b,glue) in enumerate(words):
        f=bold if b else reg
        sp=0 if (j==0 or glue) else d.textlength(" ",font=reg)
        wl=d.textlength(w,font=f)
        if cx+sp+wl>x+maxw and cx>x: cx=x; y+=lh; sp=0
        cx+=sp; d.text((cx,y),w,font=f,fill=WHITE if b else BODY); cx+=wl
    return y+lh
def card(W,H,s,out,credit):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    x=int(110*s); y=int(112*s)
    k=F("LiberationSans-Bold.ttf",int(22*s)); cx=x
    for ch in "KAUST · VSRP": d.text((cx,y),ch,font=k,fill=GOLD); cx+=d.textlength(ch,font=k)+int(4.5*s)
    y+=int(52*s)
    d.text((x,y),"Applications open all year.",font=F("LiberationSerif-Regular.ttf",int(84*s)),fill=WHITE)
    y+=int(132*s)
    segs=[("The ",0),("Visiting Student Research Program",1),(": a ",0),("paid",1),(" research internship in Saudi Arabia with ",0),("$1,000 a month",1),(", return flights and your own room, for 3rd year+ STEM and master's students. ",0),("No application fee",1),(".",0)]
    y=rich(d,x,y,segs,int(34*s),W-2*x,int(51*s))
    y+=int(62*s)
    bw,bh=int(306*s),int(100*s)
    d.rounded_rectangle([x,y,x+bw,y+bh],radius=bh//2,fill=GOLD,outline=(220,190,130),width=max(2,int(3*s)))
    d.rounded_rectangle([x+int(5*s),y+int(5*s),x+bw-int(5*s),y+bh-int(5*s)],radius=bh//2,outline=BG,width=max(2,int(3*s)))
    bf=F("LiberationSans-Bold.ttf",int(34*s)); t="Apply now"
    d.text((x+bw/2-d.textlength(t,font=bf)/2,y+bh/2-int(20*s)),t,font=bf,fill=BG)
    d.text((x+bw+int(36*s),y+bh/2-int(14*s)),"admissions.kaust.edu.sa/study/internships",font=F("LiberationSans-Regular.ttf",int(25*s)),fill=URL)
    ff=F("LiberationSans-Regular.ttf",int(22*s))
    d.text((W/2-d.textlength(credit,font=ff)/2,H-int(66*s)),credit,font=ff,fill=FOOT)
    im.save(out,quality=92)
o=sys.argv[1]; c="Taj Magsi · linkedin.com/in/tajmagsi"
card(1200,960,1.0,f"{o}/kaust-vsrp-card-linkedin-1200x960.jpg",c)
card(1600,900,1.0,f"{o}/kaust-vsrp-card-x-1600x900.jpg",c)
card(1200,630,0.66,f"{o}/kaust-vsrp-card-facebook-1200x630.jpg",c)
card(1080,1350,0.9,f"{o}/kaust-vsrp-card-instagram-1080x1350.jpg",c)
print("ok")
