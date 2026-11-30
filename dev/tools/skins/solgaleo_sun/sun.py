import colorsys,random
from PIL import Image
src=Image.open('full.png').convert('RGBA');src=src.resize((src.width//3,src.height//3),Image.NEAREST);W,Hh=src.size;sq=src.load()
def cls(p):
    r,g,b,a=p
    if a<128:return None
    h,s,v=colorsys.rgb_to_hsv(r/255,g/255,b/255);h*=360
    if v<.38:return 'ol'
    if 185<=h<=255 and s>.35:return 'face'
    if 30<=h<=65 and s>.35:return 'mane'
    if (h<30 or h>335) and s>.35:return 'red'
    if v<.55 and s<.35:return 'dark'
    if 215<=h<=290 and s>.12:return 'shade'
    return 'body'
def val(p):return colorsys.rgb_to_hsv(*(c/255 for c in p[:3]))[2]
PAL={
 'ol':['#3a0d08'],
 'dark':['#5c1a0c','#8a2a10'],          # 발 줄무늬 등 → 그을린 적갈
 'body':['#fff6c9','#ffe07a','#ffc23d'], # 하얀 몸 → 백열 플라스마 (밝음·기본·그림자)
 'shade':['#ff9a2e','#e8621c','#b8361a'],# 라벤더 그림자 → 주황·진홍
 'mane':['#fff27a','#ffc021','#f08a12'], # 금 갈기 → 노란 불꽃
 'red':['#ffffff','#fff1b0'],            # 붉은 판 → 하얗게 달아오름
 'face':['#fff6c9','#a3200f','#5a0f0a'], # 파란 얼굴 → 흑점처럼 짙은 진홍
}
def tone(c,v):
    L=PAL[c];n=len(L)
    if n==1:return L[0]
    if c=='body':return L[0] if v>.93 else (L[1] if v>.8 else L[2])
    if c=='shade':return L[0] if v>.82 else (L[1] if v>.7 else L[2])
    if c=='mane':return L[0] if v>.9 else (L[1] if v>.75 else L[2])
    if c=='face':return L[0] if v>.85 else (L[1] if v>.6 else L[2])
    if c=='red':return L[0] if v>.85 else L[1]
    if c=='dark':return L[0] if v<.47 else L[1]
H=lambda s:tuple(int(s[i:i+2],16) for i in (1,3,5))+(255,)
PADT,PADL,PADR=6,5,1
out=Image.new('RGBA',(W+PADL+PADR,Hh+PADT));q=out.load()
C={}
for y in range(Hh):
    for x in range(W):
        c=cls(sq[x,y])
        if c:C[x,y]=c;q[x+PADL,y+PADT]=H(tone(c,val(sq[x,y])))

# 안쪽 선(투명과 안 닿는 외곽선 칸)은 검정 대신 달아오른 진홍 → 몸이 빛나 보이게
inner=[]
for (x,y),c in C.items():
    if c=='ol' and all((x+a,y+b) in C for a,b in [(1,0),(-1,0),(0,1),(0,-1)]):inner.append((x,y))
for (x,y) in inner:
    nb=[C.get((x+a,y+b)) for a,b in [(1,0),(-1,0),(0,1),(0,-1)]]
    q[x+PADL,y+PADT]=H('#8a1a0e' if 'face' in nb else '#c2401a')
# 얼굴 = 흑점 원반: 진한 진홍 + 눈은 하얗게 달아오름
# 불꽃 코로나: 갈기 위쪽이 트인 칸마다 위로 솟는 불꽃 혀 (불은 위로 탐)
random.seed(3)
F=['#fff6c9','#fff27a','#ffc021','#f08a12','#d9400f']
def P(x,y,c,force=False):
    X,Y=x+PADL,y+PADT
    if 0<=X<out.width and 0<=Y<out.height and (force or q[X,Y][3]==0):q[X,Y]=H(c)
tops={}
for (x,y),c in C.items():
    if c!='mane':continue
    yy=y-1
    while (x,yy) in C and C[(x,yy)]=='ol':yy-=1
    if (x,yy) not in C and yy<y-0 and y-yy<=2:
        if x not in tops or y<tops[x]:tops[x]=y
# 왼쪽(얼굴 뒤 갈기)도: 왼쪽이 트인 칸
lefts={}
for (x,y),c in C.items():
    if c!='mane':continue
    xx=x-1
    while (xx,y) in C and C[(xx,y)]=='ol':xx-=1
    if (xx,y) not in C and x-xx<=2:
        if y not in lefts or x<lefts[y]:lefts[y]=x
flames=[]
last=-9
for x in sorted(tops):
    if x-last>=3:flames.append((x,tops[x],0));last=x
last=-9
for y in sorted(lefts):
    if y-last>=3 and lefts[y]<14:flames.append((lefts[y],y,1));last=y
for (x,y,side) in flames:
    L=random.choice([4,5,6]) if not side else random.choice([3,4])
    lean=random.choice([-1,0,0,1])
    bx,by=(x,y-1) if not side else (x-1,y)
    for i in range(L):
        t=i/(L-1);col=F[min(4,int(t*4.99))]
        w=2 if t<.5 else 1
        if side:   # 옆으로 나가다 위로 휘어 오름
            px=bx-min(i,2);py=by-max(0,i-2)
        else:
            px=bx+(lean if i>=L-2 else 0);py=by-i
        for k in range(w):P(px+k if not side else px,py if not side else py-k,col,force=(i==0))
# 바깥 외곽선은 원본 1칸만. 새 불꽃 칸 둘레에만 1칸 외곽선 추가
FL={H(c) for c in F}
add=[]
for y in range(out.height):
    for x in range(out.width):
        if q[x,y][3]:continue
        for a2,b2 in [(1,0),(-1,0),(0,1),(0,-1)]:
            X,Y=x+a2,y+b2
            if 0<=X<out.width and 0<=Y<out.height and q[X,Y] in FL and (X-PADL,Y-PADT) not in C:add.append((x,y));break
for x,y in add:q[x,y]=H('#5a1406')
# 원본 외곽선이 2칸 두께인 곳: 투명에 안 닿는 안쪽 칸은 달아오른 색으로
for (x,y),c in C.items():
    if c!='ol':continue
    X,Y=x+PADL,y+PADT
    touch=any(not(0<=X+a2<out.width and 0<=Y+b2<out.height) or q[X+a2,Y+b2][3]==0 for a2,b2 in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)])
    if not touch:
        nb=[C.get((x+a2,y+b2)) for a2,b2 in [(1,0),(-1,0),(0,1),(0,-1)]]
        q[X,Y]=H('#8a1a0e' if 'face' in nb else '#c2401a')
    else:q[X,Y]=H('#5a1406')
out.save('sun_spr.png')
src.save('791.png')
