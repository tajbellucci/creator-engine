from PIL import Image, ImageDraw, ImageFilter, ImageFont
D='/mnt/project-files/social-posts/bluedot/'
hero=Image.open(D+'screens/bluedot-home-desktop.jpg').convert('RGB')
courses=Image.open(D+'screens/bluedot-courses-section.png').convert('RGB')
# trim top hairline and bottom hairline of courses section
courses=courses.crop((0,20,courses.width,courses.height-40))
SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
SANSB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def bg(W,H):
    img=Image.new('RGB',(W,H),(12,16,34))
    glow=Image.new('RGB',(W,H),(0,0,0))
    g=ImageDraw.Draw(glow)
    g.ellipse((-W*0.3,H*0.35,W*1.3,H*1.6),fill=(30,70,170))
    g.ellipse((W*0.4,-H*0.4,W*1.4,H*0.5),fill=(60,40,120))
    glow=glow.filter(ImageFilter.GaussianBlur(W//6))
    return Image.blend(img,glow,0.55)

def frame(shot,maxw,maxh):
    bar=int(maxw*0.045)
    s=min(maxw/shot.width,(maxh-bar)/shot.height)
    w,h=int(shot.width*s),int(shot.height*s)
    shot=shot.resize((w,h),Image.LANCZOS)
    r=int(maxw*0.022)
    f=Image.new('RGB',(w,h+bar),(236,236,240))
    d=ImageDraw.Draw(f)
    for i,c in enumerate([(255,95,87),(254,188,46),(40,200,64)]):
        cx=int(bar*0.9)+i*int(bar*0.7); cy=bar//2; rr=int(bar*0.18)
        d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=c)
    f.paste(shot,(0,bar))
    m=Image.new('L',f.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,f.width-1,f.height-1),r,fill=255)
    return f,m

def card(shot,W,H,out,fs):
    img=bg(W,H)
    pad=int(W*0.06); foot=int(H*0.1)
    f,m=frame(shot,W-2*pad,H-pad-foot-pad//2)
    x=(W-f.width)//2; y=pad+((H-pad-foot-pad//2)-f.height)//2
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x+8,y+18,x+f.width+8,y+f.height+18),30,fill=150)
    sh=sh.filter(ImageFilter.GaussianBlur(24))
    img.paste(Image.new('RGB',(W,H),(0,0,0)),(0,0),sh)
    img.paste(f,(x,y),m)
    d=ImageDraw.Draw(img)
    fy=H-foot+(foot-fs)//2-int(fs*0.2)
    d.line((pad,H-foot,W-pad,H-foot),fill=(90,110,160),width=2)
    d.text((pad,fy),'BlueDot Impact · free courses · apply by 20 Dec',font=ImageFont.truetype(SANS,fs),fill=(225,230,245))
    t='Taj Magsi'; ft=ImageFont.truetype(SANSB,fs)
    d.text((W-pad-d.textlength(t,font=ft),fy),t,font=ft,fill=(255,255,255))
    img.save(out,quality=92)

# LinkedIn: hero stacked over the courses section, like scrolling the page
heroc=hero.crop((0,0,1264,700)).resize((1280,709),Image.LANCZOS)
cs=courses.resize((1280,int(courses.height*1280/courses.width)),Image.LANCZOS)
stack=Image.new('RGB',(1280,heroc.height+cs.height),(255,255,255))
stack.paste(heroc,(0,0)); stack.paste(cs,(0,heroc.height))
card(stack,1080,1350,D+'bluedot-card-linkedin-1080x1350.jpg',28)
card(courses,1600,900,D+'bluedot-card-x-1600x900.jpg',32)
