import sys
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]
F = "/usr/share/fonts/opentype/inter/"
def font(w, s): return ImageFont.truetype(F + {"b":"Inter-Bold.otf","sb":"Inter-SemiBold.otf","m":"Inter-Medium.otf","r":"Inter-Regular.otf"}[w], s)
BG=(15,27,42); GOLD=(245,185,66); WHITE=(246,244,239); MUTED=(160,176,196); TEAL=(60,198,168); PANEL=(26,41,62); DOT=(45,62,84); INK=(15,27,42)

def base(W,H,dots=True):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    d.rectangle([0,0,11,H],fill=GOLD)
    if dots:
        for x in range(W-240,W-10,27):
            for y in range(28,200,27): d.ellipse([x,y,x+3,y+3],fill=DOT)
    return im,d

def check(d,x,y,r=22):
    d.ellipse([x,y,x+2*r,y+2*r],fill=TEAL)
    d.line([(x+r*0.55,y+r*1.02),(x+r*0.9,y+r*1.38),(x+r*1.5,y+r*0.68)],fill=INK,width=max(3,r//6))

def pill(d,x,y,text,f,padx=28,pady=14):
    w=d.textlength(text,font=f); b=f.getbbox(text); h=b[3]-b[1]
    d.rounded_rectangle([x,y,x+w+2*padx,y+h+2*pady+6],radius=(h+2*pady)//2+3,fill=GOLD)
    d.text((x+padx,y+pady-b[1]+3),text,font=f,fill=INK)
    return y+h+2*pady+6

def footer(d,x,y): d.text((x,y),"Shared by Taj Magsi  ·  AI educator, Karachi",font=font("r",30),fill=MUTED)

def checklist(d,x,y,items,f,gap):
    for it in items:
        check(d,x,y+4); d.text((x+64,y),it,font=f,fill=WHITE); y+=gap
    return y

# Portrait 1080x1350 (LinkedIn + Instagram cover)
def portrait(name):
    im,d=base(1080,1350); x=92
    d.text((x,112),"KAUST  ·  VISITING STUDENT RESEARCH",font=font("sb",27),fill=GOLD)
    d.text((x,160),"Research internship in Saudi Arabia",font=font("b",42),fill=WHITE)
    d.text((x-6,290),"$1,000",font=font("b",230),fill=GOLD)
    d.text((x,560),"a month, plus flights",font=font("b",58),fill=WHITE)
    d.text((x,640),"and a room of your own.",font=font("b",58),fill=WHITE)
    y=checklist(d,x,770,["Return flights paid","Private bedroom and bathroom","No application fee"],font("m",40),74)
    y=pill(d,x,y+36,"Apply any time of year",font("b",40))
    d.text((x,y+34),"3rd year+ STEM or master's students, GPA 3.5+.",font=font("r",32),fill=MUTED)
    d.line([(x,1228),(990,1228)],fill=DOT,width=2); footer(d,x,1258)
    im.save(f"{OUT}/{name}",quality=92)

# Landscape (X 1600x900, Facebook 1200x630)
def landscape(name,W,H,s):
    im,d=base(W,H); x=int(96*s)
    d.text((x,int(92*s)),"KAUST  ·  VISITING STUDENT RESEARCH",font=font("sb",int(29*s)),fill=GOLD)
    d.text((x,int(140*s)),"Research internship in Saudi Arabia",font=font("b",int(44*s)),fill=WHITE)
    d.text((x-6,int(250*s)),"$1,000",font=font("b",int(190*s)),fill=GOLD)
    d.text((x,int(480*s)),"a month, plus flights",font=font("b",int(50*s)),fill=WHITE)
    d.text((x,int(552*s)),"and a room of your own.",font=font("b",int(50*s)),fill=WHITE)
    px=int(940*s); py=int(250*s)
    d.rounded_rectangle([px,py,W-int(86*s),py+int(440*s)],radius=int(28*s),fill=PANEL)
    f=font("m",int(36*s)); yy=py+int(40*s)
    for it in ["Flights paid","Private room","No fee","2 to 6 months"]:
        check(d,px+int(40*s),yy+4,int(22*s)); d.text((px+int(102*s),yy),it,font=f,fill=WHITE); yy+=int(72*s)
    pill(d,px+int(40*s),yy+int(14*s),"Apply any time",font("b",int(36*s)),padx=int(26*s),pady=int(12*s))
    d.text((x,H-int(80*s)),"Shared by Taj Magsi  ·  AI educator, Karachi",font=font("r",int(30*s)),fill=MUTED)
    im.save(f"{OUT}/{name}",quality=92)

# Instagram slides
def slide(n,kicker,title,items,note=None,cta=None):
    im,d=base(1080,1350); x=92
    d.text((x,112),kicker,font=font("sb",28),fill=GOLD)
    y=170
    for line in title: d.text((x,y),line,font=font("b",84),fill=WHITE); y+=102
    y+=80
    f=font("m",48)
    for it in items:
        lines=it if isinstance(it,list) else [it]
        check(d,x,y+6,26)
        for i,l in enumerate(lines): d.text((x+76,y+i*62),l,font=f,fill=WHITE)
        y+=62*len(lines)+52
    if cta: y=pill(d,x,y+30,cta,font("b",46))+10
    if note: d.text((x,y+30),note,font=font("r",36),fill=MUTED)
    d.text((990-60,1258),f"{n}/6",font=font("sb",30),fill=MUTED)
    footer(d,x,1258)
    im.save(f"{OUT}/kaust-vsrp-instagram-slide{n}-1080x1350.jpg",quality=92)

portrait("kaust-vsrp-linkedin-1080x1350.jpg")
im=Image.open(f"{OUT}/kaust-vsrp-linkedin-1080x1350.jpg"); im.save(f"{OUT}/kaust-vsrp-instagram-slide1-1080x1350.jpg",quality=92)
landscape("kaust-vsrp-x-1600x900.jpg",1600,900,1.0)
landscape("kaust-vsrp-facebook-1200x630.jpg",1200,630,0.7)
slide(2,"WHAT YOU GET",["Fully funded,","2 to 6 months"],["$1,000 a month stipend","Return flights to KAUST","Private bedroom and bathroom",["Access to KAUST's core","labs and facilities"],"You choose your start date"])
slide(3,"WHAT YOU DON'T NEED",["No fee.","No deadline."],["No application fee","Apply any month of the year",["No English score yet? KAUST","can send a Duolingo test token"]])
slide(4,"WHO CAN APPLY",["The condition"],[["3rd year+ bachelor's or","master's student in STEM"],"GPA 3.5 or more out of 4",["IELTS 6.5 (6 in each)","or Duolingo 110"],["Graduated? OK if it's within a","year of your start date"]],note="Not for PhD students or KAUST alumni.")
slide(5,"HOW TO APPLY",["5 things to","get ready"],[["Pick 1 project from 100+","faculty research projects"],"CV and transcripts in English","A statement of purpose",["1 faculty recommender","(KAUST emails them)"],"Passport valid 6+ months"])
slide(6,"SAVE THIS",["Applications are","open all year."],[["Search \"KAUST VSRP\"","on KAUST's website"],["Send this to one STEM friend","with a 3.5 GPA"]],cta="Apply any time of year")
print("ok")
