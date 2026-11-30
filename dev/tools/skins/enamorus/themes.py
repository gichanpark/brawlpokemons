from skins import *
import math
OUT={}
# ---------------- 1 발렌타인 초콜릿
def choco(fo):
    s=S(fo,top=2)
    pal={'cloak':['#a0623a','#6e3a20','#42200f','#ff8fc0','#e0457f','#a3245a'],
         'horn':['#ffc2dc','#e0457f'],'cloud':['#fff7ec','#ecd2b8','#b88c6a'],'fluff':['#fff7ec','#ecd2b8'],
         'skin':['#f7a8c6','#d9668f','#a3245a'],'limb':['#f7a8c6','#a0623a','#6e3a20','#42200f']}
    s.recolor(pal)
    # 초콜릿 위 금박 하트 리본 매듭 (뿔 하트 가운데 아래)
    if fo==0:
        s.patch(12,5,["oKo","KkK",".K."],{'o':'#e0457f','K':'#ffc2dc','k':'#fff3f8'})
        for (x,y) in [(6,32),(12,34),(18,31),(22,33),(9,35),(16,36)]:s.P(x,y,'#ff8fc0')   # 크림 위 스프링클
        for (x,y) in [(4,34),(14,32),(20,35)]:s.P(x,y,'#7cc7ff')
    else:
        s.patch(7,9,[".oKo.","oKkKo","..K.."],{'o':'#e0457f','K':'#ffc2dc','k':'#fff3f8'})
        for (x,y) in [(4,23),(20,24),(26,25),(12,27),(16,26)]:s.P(x,y,'#ff8fc0')
        for (x,y) in [(9,26),(23,23),(29,24)]:s.P(x,y,'#7cc7ff')
    return s
# ---------------- 2 큐피드 천사
def cupid(fo):
    s=S(fo,top=3)
    pal={'cloak':['#fffdf7','#e6dcef','#ab9bc4','#fffdf7','#e6dcef','#ab9bc4'],
         'horn':['#fde68a','#d9a521'],'cloud':['#fff0f5','#f2bcd0','#c98aa5'],'fluff':['#fffdf7','#ddd3e6'],
         'skin':['#ffb3d0','#e0699a','#b23a6a'],'limb':['#ffb3d0','#e0699a','#b23a6a','#7a2a4a'],'eye':['#7fd8ff','#2f7fb0']}
    s.recolor(pal)
    G={'o':'#9a6b12','Y':'#fde68a','y':'#d9a521','w':'#fffbe0'}
    halo=["..ooooooo..",".oYwYYYYyo.","..ooooooo.."]
    if fo==0:s.patch(9,-3,halo,G)
    else:s.patch(2,-2,halo,G)
    Wg={'W':'#ffffff','w':'#bcd2ff','k':'#3a4a7a'}
    if fo==0:
        sash=[(x,21+(x-7)//2) for x in range(6,21)]
        wing=(22,17,["....kk","..kkWk",".kWWWk","kWWwwk","kWwkwk",".k.k.k"])
    else:
        sash=[(x,13+(x-17)//2) for x in range(17,33)]
        wing=(21,8,["......kk","....kkWk","...kWWWk","..kWWwwk",".kWWwwk.","kWWwwk..","kWwkwk..",".kk.k..."])
    for i,(x,y) in enumerate(sash):
        if s.reg(x,y)=='cloak':s.P(x,y,'#fde68a' if i%3 else '#d9a521')
        if s.reg(x,y+1)=='cloak':s.P(x,y+1,'#b8860b')
    s.patch(wing[0],wing[1],wing[2],Wg)
    return s
# ---------------- 3 월하노인 (한복)
def wolha(fo):
    s=S(fo,top=1)
    pal={'cloak':['#e5484d','#b0222e','#6e0f1e','#f5cf5a','#c89228','#8a5a1a'],
         'horn':['#ff5a5a','#b0222e'],'cloud':['#f6f3ea','#b9c4d6','#7d8aa3'],'fluff':['#ffffff','#cfd6e2'],
         'limb':[None,None,None,None]}
    s.recolor(pal)
    T='#e0262f'
    if fo==0:
        s.patch(12,19,["WWWW","oRRo",".Rr.",".R.r"],{'W':'#f6f3ea','o':'#6e0f1e','R':'#ff5a5a','r':'#b0222e'})  # 동정·고름
        for (x,y) in [(4,22),(5,23),(4,24),(3,25),(2,26),(1,27)]:s.P(x,y,T)                                # 손가락에 감긴 붉은 실
        for (x,y) in [(34,16),(34,17),(33,18)]:s.P(x,y,T)
    else:
        for (x,y) in [(33,26),(34,27),(35,27),(36,28),(37,29)]:s.P(x,y,T)
        s.patch(16,16,["W","W","W"],{'W':'#f6f3ea'})
    return s
# ---------------- 4 흑장미 마녀
def witch(fo):
    s=S(fo,top=1)
    pal={'cloak':['#5a3f6b','#34243f','#1b1124','#e0306a','#a0123f','#5c0a26'],
         'horn':['#5a3f6b','#2b1d36'],'cloud':['#9a78b4','#6a4c86','#3a2850'],'fluff':['#e9dff0','#a990bf'],
         'skin':['#f2c8d8','#c98aa5','#8c3a5c'],'limb':['#f2c8d8','#c98aa5','#8c3a5c','#4a2340'],'eye':['#ff6b8a','#a0123f']}
    s.recolor(pal)
    R={'o':'#5c0a26','R':'#e0306a','r':'#a0123f','L':'#3f7a4a'}
    if fo==0:
        s.patch(12,5,[".RR","RrR","oRo",".L."],R)         # 뿔 하트 아래 장미
        s.patch(26,12,["RR","rR"],R)
    else:
        s.patch(6,9,[".RR.","RrRR",".oR.","..L."],R)
        s.patch(22,4,["RR","rR"],R)
    return s
# ---------------- 5 물리치료사
def physio(fo):
    s=S(fo,top=1)
    pal={'cloak':['#5fd0c4','#2f9c93','#17615c','#5fd0c4','#2f9c93','#17615c'],
         'horn':['#6fb6ff','#2f6fc8'],'fluff':['#ffffff','#c9d6de'],
         'skin':['#f7a0c4','#d35f8c','#a33a64'],'eye':None}
    pal={k:v for k,v in pal.items() if v}
    if fo==0:
        def ball(x,y,c,r):
            if r!='cloud' or c=='#':return None
            cx,cy=10,31;d=(x-cx)+(y-cy)*1.3
            if (x,y) in [(7,31),(8,31),(7,32)]:return '#e8f4ff'
            return '#5aa9f0' if d<4 else ('#2f74c8' if d<13 else '#1c4b8c')
        s.recolor(pal,ball)
        # 울퉁불퉁한 구름 아래를 매끈한 짐볼 아래로
        s.patch(3,36,["#BBBBBBBBBBBBBBBBBBB##","._##BBBBBBBBBBBBBB##__","..__################___"],{'#':OL,'B':'#1c4b8c'})
        for (x,y) in [(25,29),(26,29),(25,30),(26,30),(27,30),(25,31),(26,31)]:s.P(x,y,'_')
        s.P(24,29,OL);s.P(24,30,OL);s.P(25,30,OL)
        for (x,y) in [(4,22),(4,24),(5,25)]:s.P(x,y,'#6fb6ff')     # 팔 키네시오 테이프
        s.patch(13,23,["WRW","RRR","WRW"],{'W':'#ffffff','R':'#e5484d'})   # 가슴 명찰 십자
    else:
        def towel(x,y,c,r):
            if r=='cloud' and c!='#':
                if y in (22,23) and x>=17:return '#5fd0c4' if c=='W' else '#2f9c93'
                return '#ffffff' if c=='W' else '#c9d6de'
        s.recolor(pal,towel)
        for (x,y) in [(33,27),(34,28),(35,29)]:s.P(x,y,'#6fb6ff')
        s.patch(24,13,["WRW","RRR","WRW"],{'W':'#ffffff','R':'#e5484d'})
    return s
TH={'choco':choco,'cupid':cupid,'wolha':wolha,'witch':witch,'physio':physio}
if __name__=='__main__':
    rows=[]
    for fo in (0,1):
        ims=[S(fo,top=4).im]+[TH[k](fo).im for k in TH]
        rows.append(ims)
    m=6;W=max(sum(i.width*m+16 for i in r) for r in rows);Hh=sum(max(i.height*m for i in r)+16 for r in rows)
    c=Image.new('RGBA',(W,Hh),(198,222,160,255));yy=0
    for r in rows:
        x=0
        for i in r:
            b=i.resize((i.width*m,i.height*m),Image.NEAREST);c.paste(b,(x,yy+max(j.height*m for j in r)-b.height),b);x+=b.width+16
        yy+=max(j.height*m for j in r)+16
    c.save('sheet.png')
