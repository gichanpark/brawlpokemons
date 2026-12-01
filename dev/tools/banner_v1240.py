# v1.24.0 이벨타르 + 특수 발판 배너 (1200x380, 도트)
from PIL import Image,ImageDraw,ImageFont
import random
random.seed(1240)
R='/home/claude/brawlpokemons/'
W,H=1200,380;S=3;w,h=W//S,H//S
bg=Image.new('RGBA',(w,h));d=ImageDraw.Draw(bg)
for y in range(h):
    t=y/h;d.line([(0,y),(w,y)],fill=(int(26+30*t),int(6+4*t),int(14+8*t),255))
for _ in range(90):
    x,y=random.randrange(w),random.randrange(h);d.point((x,y),fill=random.choice([(239,68,68,255),(255,255,255,255),(127,29,29,255)]))
im=Image.open('/home/claude/yv/oa.png').convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((150,150),Image.LANCZOS)
a=im.split()[3].point(lambda v:255 if v>110 else 0)
sil=Image.new('RGBA',(im.width+4,im.height+4))
for dx in range(5):
    for dy in range(5):
        if (dx-2)**2+(dy-2)**2<=4:sil.paste((239,68,68,255),(dx,dy,dx+im.width,dy+im.height),a)
q=im.quantize(12).convert('RGBA');q.putalpha(a);sil.alpha_composite(q,(2,2))
bg.alpha_composite(sil,(w-sil.width-4,(h-sil.height)//2))
spr=Image.open('/home/claude/yv/reg.png').convert('RGBA');spr=spr.crop(spr.getbbox())
# 발판 그림 (왼쪽): 점프대·가속·진흙
def jump(x0,y0):
    for b in range(16):
        for a2 in range(16):
            dd=((a2-7.5)**2+(b-7.5)**2)**.5
            if dd>7.6:continue
            c=(31,41,55) if dd>6.6 else (250,204,21) if dd>5.4 else (161,98,7) if dd>4.4 else (51,65,85)
            bg.putpixel((x0+a2,y0+b),c+(255,))
    for k,(u,v) in enumerate([(9,7),(10,7),(8,6),(8,8),(11,7),(9,5),(9,9)]):bg.putpixel((x0+u,y0+v),(254,240,138,255))
def spd(x0,y0):
    d.rectangle([x0+1,y0+1,x0+14,y0+14],fill=(22,78,99));d.rectangle([x0+2,y0+2,x0+13,y0+13],fill=(8,145,178))
    for yy in (4,9):
        for u,v in [(0,0),(-1,1),(1,1),(-2,2),(2,2)]:bg.putpixel((x0+7+u,y0+yy+v),(165,243,252,255))
def mud(x0,y0):
    for b in range(1,15):
        for a2 in range(1,15):
            if min(a2,b,15-a2,15-b)<1+((a2*13+b*7)%9>6):continue
            hh=(a2*13+b*7)%9;bg.putpixel((x0+a2,y0+b),(74,46,23,255) if hh==0 else (139,90,43,255) if hh<3 else (107,68,35,255))
jump(14,82);spd(34,82);mud(54,82)
big=bg.resize((W,H),Image.NEAREST);d2=ImageDraw.Draw(big);d2.fontmode='1'
fp=R+'dev/assets/gfont.ttf'
def ct(txt,x,y,sz,fill,o=3,anchor='l'):
    f=ImageFont.truetype(fp,sz);tw=d2.textlength(txt,font=f);x=x-(tw/2 if anchor=='c' else 0)
    for dx in range(-o,o+1):
        for dy in range(-o,o+1):d2.text((x+dx,y+dy),txt,font=f,fill=(17,17,17))
    d2.text((x,y),txt,font=f,fill=fill)
ct('신규 전설',40,40,34,(252,165,165));ct('이벨타르 등장!',40,84,64,(255,255,255))
ct('데스윙 · 블랙홀이클립스 · 다크오라',40,170,26,(253,224,71))
ct('점프대 · 가속 발판 · 진흙  +  새 맵',40,300,28,(165,243,252))
big.save(R+'notice/v1240.png');print('ok')
