# v1.22.28 트로피 +2 이벤트 배너 (1200x380, 도트 ×4) — 붉은 시즌 1 배경, 직접 찍은 트로피
from PIL import Image,ImageDraw,ImageFont
import random
random.seed(12228)
R='/home/claude/brawlpokemons/'
W,H=1200,380;S=4;w,h=W//S,H//S
bg=Image.new('RGBA',(w,h));d=ImageDraw.Draw(bg)
for y in range(h):
    t=y/h;d.line([(0,y),(w,y)],fill=(int(70-30*t),int(14+4*t),int(24+14*t),255))
for _ in range(60):
    x,y=random.randrange(w),random.randrange(h);d.point((x,y),fill=random.choice([(253,224,71,255),(255,255,255,255),(252,165,165,255)]))
# 트로피 (24x28 도트): 외곽 #313131, 금색 3단계, 빛은 왼쪽 위
T=["......OOOOOOOOOOOO......",
   ".OOOO.OHHLLLLLLLMO.OOOO.",
   "OLLLOOOHLLLLLLLLMOOLLLMO",
   "OLOOOOOHLLLLLLLLMOOOOOMO",
   "OLO...OHLLLLLLLLMO...OMO",
   "OLO...OHLLLLLLLMMO...OMO",
   ".OLO..OLLLLLLLLMMO..OMO.",
   "..OLOOOLLLLLLLMMMOOOMO..",
   "...OOLLOLLLLLLMMMOMMO...",
   ".....OOOLLLLLMMMOOO.....",
   ".......OOLLLMMMOO.......",
   ".........OLLMMO.........",
   "..........OLMO..........",
   "..........OLMO..........",
   ".........OLLMMO.........",
   "........OOOOOOOO........",
   ".......OLLLLLLLMMO......",
   "......OLLLLLLLLLMMO.....",
   "......OMMMMMMMMMMMO.....",
   "......OOOOOOOOOOOOO.....",]
C={'O':(49,49,49,255),'H':(255,251,214,255),'L':(250,204,21,255),'M':(180,120,10,255)}
tr=Image.new('RGBA',(24,len(T)))
for y,row in enumerate(T):
    for x,ch in enumerate(row.ljust(24,'.')):
        if ch in C:tr.putpixel((x,y),C[ch])
tr=tr.resize((tr.width*3,tr.height*3),Image.NEAREST)
bg.alpha_composite(tr,(30,(h-tr.height)//2))
big=bg.resize((W,H),Image.NEAREST);d=ImageDraw.Draw(big);d.fontmode='1'
fp=R+'dev/assets/gfont.ttf'
def ct(txt,x,y,sz,fill,o=3):
    f=ImageFont.truetype(fp,sz);tw=d.textlength(txt,font=f);x=x-tw/2
    for dx in range(-o,o+1,2):
        for dy in range(-o,o+1,2):d.text((x+dx,y+dy),txt,font=f,fill=(20,6,10))
    d.text((x,y),txt,font=f,fill=fill)
ct('v1.22.28  ·  시즌 1 종료 D-1 이벤트',720,40,28,(252,165,165))
ct('이기면 트로피 +2!',720,110,72,(253,224,71),4)
ct('오늘 밤 12시까지 · 승리 8 → 10 · 쇼다운 1등 10 → 12',720,230,26,(255,255,255))
ct('(1~3등 제외)',720,280,24,(226,232,240))
big.convert('RGB').save(R+'notice/v12228.png')
