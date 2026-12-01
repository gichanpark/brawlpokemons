# v1.23.0 마그마단 vs 아쿠아단 이벤트 배너 (1200x380, 도트)
from PIL import Image,ImageDraw,ImageFont
import random,json,base64,io,sys
random.seed(1230)
R='/home/claude/brawlpokemons/';T='/home/claude/team/'
W,H=1200,380;S=3;w,h=W//S,H//S
bg=Image.new('RGBA',(w,h));d=ImageDraw.Draw(bg)
for y in range(h):
    for x in range(w):
        t=x/w;k=y/h
        if x<w//2-6+int((y-h/2)*.25):bg.putpixel((x,y),(int(70+40*(1-k)),int(14+8*(1-k)),int(18+6*(1-k)),255))
        else:bg.putpixel((x,y),(int(10+8*(1-k)),int(40+30*(1-k)),int(90+50*(1-k)),255))
for _ in range(120):
    x,y=random.randrange(w),random.randrange(h);left=x<w//2
    d.point((x,y),fill=random.choice([(255,140,60,255),(255,210,90,255)]) if left else random.choice([(160,220,255,255),(255,255,255,255)]))
sys.path.insert(0,R+'dev/tools/team_marks');import os;os.chdir(T)
import marks,mag2
mg=marks.img(mag2.build(),marks.PM);aq=marks.img(marks.AQU,marks.PA)
def sil(f,col,rim,sz):
    im=Image.open(f).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((sz,sz),Image.LANCZOS)
    a=im.split()[3].point(lambda v:255 if v>110 else 0)
    o=Image.new('RGBA',(im.width+2,im.height+2))
    for dx in range(3):
        for dy in range(3):o.paste(rim,(dx,dy,dx+im.width,dy+im.height),a)
    o.paste(col,(1,1,1+im.width,1+im.height),a);return o
g=sil(T+'oa383.png',(40,8,10,255),(255,110,60,255),112);k=sil(T+'oa382.png',(6,16,40,255),(110,200,255,255),112)

bg.alpha_composite(g,(6,h-g.height+6));bg.alpha_composite(k,(w-k.width-6,h-k.height+6))
m1=mg.resize((mg.width*2,mg.height*2),Image.NEAREST);m2=aq.resize((aq.width*2,aq.height*2),Image.NEAREST)
bg.alpha_composite(m1,(118,10));bg.alpha_composite(m2,(w-118-m2.width,4))
big=bg.resize((W,H),Image.NEAREST);d=ImageDraw.Draw(big);d.fontmode='1'
fp=R+'dev/assets/gfont.ttf'
def ct(txt,x,y,sz,fill,o=3):
    f=ImageFont.truetype(fp,sz);tw=d.textlength(txt,font=f);x=x-tw/2
    for dx in range(-o,o+1,1):
        for dy in range(-o,o+1,1):d.text((x+dx,y+dy),txt,font=f,fill=(17,17,17))
    d.text((x,y),txt,font=f,fill=fill)
ct('마그마단',W/2-150,140,52,(255,120,90));ct('VS',W/2,150,44,(253,224,71));ct('아쿠아단',W/2+150,140,52,(140,210,255))
ct('12/1 오후 1시 ~ 12/7 오전 10시',W/2,215,28,(255,255,255))
ct('이긴 팀 전원에게 그란돈 · 가이오가!',W/2,262,30,(253,224,71))
big.save(R+'notice/v1230.png');print('ok')
