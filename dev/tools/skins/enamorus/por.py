from PIL import Image
from themes import H
BG={'#87c7cf','#afdfaf','#e7f7af','#f7f7bf'}
ROLE={'#37273f':('ol',0),'#67475f':('cloak',1),'#8f6f77':('cloak',0),'#ff9fc7':('skin',0),'#ef87a7':('skin',1),'#bf7797':('skin',2),'#ffc7e7':('skin',3),
 '#fff7ff':('white',0),'#c8cbd0':('white',1),'#d7472f':('spot',0),'#9f274f':('spot',1),'#ffc737':('eye',0)}
def bgmask(im):
    q=im.load();W,Hh=im.size;seen=set();st=[(x,y) for x in range(W) for y in (0,Hh-1)]+[(x,y) for y in range(Hh) for x in (0,W-1)]
    while st:
        x,y=st.pop()
        if (x,y) in seen or not(0<=x<W and 0<=y<Hh):continue
        if '#%02x%02x%02x'%q[x,y][:3] not in BG:continue
        seen.add((x,y));st+=[(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
    return seen
class Por:
    def __init__(s,fo):
        s.fo=fo;s.im=Image.open(['por_905.png','por_10249.png'][fo]).convert('RGBA');s.q=s.im.load();s.bg=bgmask(s.im)
        s.src=s.im.copy();s.sq=s.src.load()
    def col(s,x,y):return '#%02x%02x%02x'%s.sq[x,y][:3]
    def region(s,x,y):
        if (x,y) in s.bg:return 'bg'
        c=s.col(x,y);r=ROLE.get(c,('?',0))[0]
        if r=='white':
            if s.fo==0:return 'horn' if y<=12 else 'fluff'
            return 'horn' if y<=13 and x>=8 else ('fluff' if x>=12 and y>=16 else 'cloud')
        return r
    def recolor(s,pal):
        for y in range(40):
            for x in range(40):
                r=s.region(x,y)
                if r=='bg':continue
                c=s.col(x,y);t=ROLE.get(c,('?',0))[1]
                if r in pal and t<len(pal[r]) and pal[r][t]:s.q[x,y]=H(pal[r][t])
    def P(s,x,y,c):
        if 0<=x<40 and 0<=y<40:s.q[x,y]=H(c)
    def patch(s,x0,y0,rows,pal):
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch!='.':s.P(x0+i,y0+j,pal[ch])
    def limit(s,n=15):
        from collections import Counter
        while True:
            C=Counter(s.q[x,y] for y in range(40) for x in range(40))
            if len(C)<=n:return
            bgc={H(c) for c in BG}
            L=[c for c in C if c not in bgc]
            best=None
            for i,a in enumerate(L):
                for b in L[i+1:]:
                    d=sum((a[k]-b[k])**2 for k in range(3))
                    if best is None or d<best[0]:best=(d,a,b)
            _,a,b=best;fr,to=(a,b) if C[a]<C[b] else (b,a)
            for y in range(40):
                for x in range(40):
                    if s.q[x,y]==fr:s.q[x,y]=to
    def ncol(s):return len(set(s.im.getdata()))
def choco(fo):
    p=Por(fo);p.recolor({'ol':['#2a160c'],'cloak':['#a0623a','#6e3a20'],'spot':['#ff8fc0','#c2306b'],'horn':['#ffc2dc','#e0457f'],
        'cloud':['#fff7ec','#ecd2b8'],'fluff':['#fff7ec','#ecd2b8']});return p
def cupid(fo):
    p=Por(fo);p.recolor({'ol':['#3a2a55'],'cloak':['#fffdf7','#d8cbe6'],'spot':['#e6dcef','#ab9bc4'],'horn':['#fde68a','#c99418'],'eye':['#7fd8ff']})
    if fo==0:p.patch(11,0,["YYYYYYYYYYYYYYY","yyyyyyyyyyyyyyy"],{'Y':'#fde68a','y':'#c99418'})
    else:p.patch(10,0,[".yyyyyyyyyyyyyyyyy.","yYYYYYYYYYYYYYYYYYy",".yyyyyyyyyyyyyyyyy."],{'Y':'#fde68a','y':'#c99418'})
    return p
def wolha(fo):
    p=Por(fo);p.recolor({'ol':['#2a0a10'],'cloak':['#e5484d','#a31f2a'],'spot':['#f5cf5a','#c89228'],'horn':['#ff5a5a','#b0222e'],'cloud':['#f6f3ea','#b9c4d6'],'fluff':['#ffffff','#cfd6e2']});return p
def witch(fo):
    p=Por(fo);p.recolor({'ol':['#160d1e'],'cloak':['#5a3f6b','#34243f'],'spot':['#e0306a','#8a0f36'],'horn':['#5a3f6b','#34243f'],
        'cloud':['#9a78b4','#6a4c86'],'fluff':['#e9dff0','#a990bf'],'skin':['#f2c8d8','#d9a0b8','#a8678a','#fbe6ee'],'eye':['#ff6b8a']})
    R={'o':'#160d1e','R':'#e0306a','r':'#8a0f36','L':'#3f7a4a'}
    if fo==0:p.patch(17,4,[".oo.","oRRo","oRro",".oo."],R)
    else:p.patch(16,10,[".oo.","oRRo","oRro",".oo."],R)
    return p
def physio(fo):
    p=Por(fo);p.recolor({'ol':['#0f3b38'],'cloak':['#5fd0c4','#2f9c93'],'spot':['#5fd0c4','#2f9c93'],'horn':['#6fb6ff','#2f6fc8'],'cloud':['#ffffff','#c9d6de']})
    X={'W':'#ffffff','R':'#e5484d'}
    if fo==0:p.patch(4,30,["WRW","RRR","WRW"],X)
    else:p.patch(2,15,["WRW","RRR","WRW"],X)
    return p
PT={'choco':choco,'cupid':cupid,'wolha':wolha,'witch':witch,'physio':physio}
if __name__=='__main__':
    m=6;c=Image.new('RGBA',(6*(40*m+10),2*(40*m+10)),(255,255,255,255))
    for fo in (0,1):
        ims=[Por(fo)]+[PT[k](fo) for k in PT]
        for i,p in enumerate(ims):
            p.limit()
            print(fo,i,p.ncol());c.paste(p.im.resize((40*m,40*m),Image.NEAREST),(i*(40*m+10),fo*(40*m+10)))
    c.save('psheet.png')
