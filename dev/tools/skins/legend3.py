# 고유 스킨 없던 전설: 백야 이벨타르 / 사흉수 테마 '봉인된 재앙' 딩루·파오젠
import sys,re,io,base64,json,random,colorsys
sys.path.insert(0,'/home/claude/brawlpokemons/dev/tools/legend_hand')
from PIL import Image
R='/home/claude/brawlpokemons/'
src=open(R+'dev/tools/legend_skins.py').read()
ns={};exec(src.split('def uri')[0].replace("ic=open(R+'dev/assets/icons.js').read();pc=open(R+'dev/assets/por.js').read()",""),ns)
recolor=ns['recolor'];bgmask=ns['bgmask'];Hx=ns['H']
ic=open(R+'dev/assets/icons.js').read();pc=open(R+'dev/assets/por.js').read()
def get(s,k):
    m=re.search(r'"%s":\s*"data:image/png;base64,([^"]+)"'%re.escape(k),s);return Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert('RGBA')
def scale_of(im):
    for s in (4,3,2):
        if im.width%s or im.height%s:continue
        n=im.resize((im.width//s,im.height//s),Image.NEAREST)
        if n.resize(im.size,Image.NEAREST).tobytes()==im.tobytes():return s,n
    return 1,im
h=lambda c:Hx(c)+(255,)
def L(p):return colorsys.rgb_to_hls(*[v/255 for v in p[:3]])[1]
def mix(a,b,t):return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))+(255,)
TH={
 'yveltal':{'id':'byakuya','nm':'백야 이벨타르','ol':'#141b2e','n':['#7d87a6','#b9c3dc','#e6ebf7','#ffffff'],'p':['#0b3d4a','#0891b2','#5eead4','#ecfeff'],'s':['#1e2a55','#4f6bd8','#a5b4fc','#eef2ff'],'star':('#ffffff','#a5f3fc'),'nprim':2},
 'tinglu':{'id':'seal','nm':'봉인된 재앙 딩루','ol':'#000000','n':['#0a0a0e','#2a2a35','#4f4f60','#8a8aa0'],'p':['#0a0a0e','#2a2a35','#4f4f60','#8a8aa0'],'s':['#0f3b2e','#1f7a5a','#4fd1a0','#d1fae5'],'nprim':1},
 'chienpao':{'id':'seal','nm':'봉인된 재앙 파오젠','ol':'#000000','n':['#08080b','#15151c','#26262f','#3d3d4a'],'p':['#3d2508','#9a5b13','#e0a63a','#fff3c4'],'s':['#0f3b2e','#1f7a5a','#4fd1a0','#d1fae5']},
 'chiyu':{'id':'seal','nm':'봉인된 재앙 위유이','ol':'#000000','n':['#0a0a0e','#2a2a35','#4f4f60','#8a8aa0'],'p':['#0a0a0e','#2a2a35','#4f4f60','#8a8aa0'],'s':['#0f3b2e','#1f7a5a','#4fd1a0','#d1fae5']},
 'wochien':{'id':'seal','nm':'봉인된 재앙 총지엔','ol':'#000000','n':['#0a0a0e','#2a2a35','#4f4f60','#8a8aa0'],'p':['#0a0a0e','#2a2a35','#4f4f60','#8a8aa0'],'s':['#0f3b2e','#1f7a5a','#4fd1a0','#d1fae5']},
}
IDS={'yveltal':'717','tinglu':'1003','chienpao':'1002','chiyu':'1004','wochien':'1001'}
TAL=['oooo','oRYo','oRRo','oYRo','oRRo','oooo']   # 붉은 부적
# 검은 몸 + 원래 포인트 색 유지: 포인트(KEEP 색상 범위)는 그대로, 나머지는 밝기에 따라 검은 램프로
KEEP={'tinglu':lambda hh,s,l:(hh<15 or hh>340) and s>.45,'chienpao':lambda hh,s,l:185<=hh<=250 and s>.25,'chiyu':lambda hh,s,l:(hh<=60 or hh>340) and s>.5 and l>.3,'wochien':lambda hh,s,l:(65<=hh<=160 and s>.08 and .25<l<.72) or (10<=hh<=40 and s>.7)}
BLKR={'tinglu':['#0a0a0e','#22222c','#3c3c4a','#62627a'],'chienpao':['#08080b','#191920','#2c2c38','#4a4a5c'],'chiyu':['#0a0a0e','#22222c','#3c3c4a','#62627a'],'wochien':['#08080b','#1c1c22','#33333e','#55556a']}
def blacken(im,k,BG=set()):
    im=im.copy();px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            p=px[x,y]
            if p[3]<128 or (x,y) in BG:continue
            hh,l,s_=colorsys.rgb_to_hls(*[v/255 for v in p[:3]]);hh*=360
            if l<.13 or KEEP[k](hh,s_,l):continue
            px[x,y]=ns['ramp'](BLKR[k],(l-.13)/.8)+(255,)
    return im
def sprite(k):
    T=TH[k];orig=get(ic,IDS[k]);s,n=scale_of(orig)
    im=blacken(n,k) if k in KEEP else recolor(n,T);px=im.load();o=n.load();w,hh=im.size
    C={}
    for y in range(hh):
        for x in range(w):
            p=o[x,y];C[x,y]='T' if p[3]<128 else ('O' if L(p)<.13 else 'B')
    g=lambda x,y:C.get((x,y),'T')
    for (x,y),v in C.items():
        if v=='O':px[x,y]=h(T['ol'])
    # 왼쪽 위 테두리 안쪽 림라이트, 아래쪽 어둡게
    for (x,y),v in C.items():
        if v!='B':continue
        if (g(x,y-1)=='O' and g(x,y-2)=='T') or (g(x-1,y)=='O' and g(x-2,y)=='T'):px[x,y]=mix(px[x,y],(255,255,255),.3)
        elif g(x,y+1)=='O' and g(x,y+2)=='T':px[x,y]=mix(px[x,y],(0,0,0),.2)
    if k=='yveltal':  # 날개 끝에 별빛
        rnd=random.Random(7);c1,c2=T['star'];cnt=0
        for _ in range(4000):
            x=rnd.randrange(1,w-1);y=rnd.randrange(1,hh-1)
            if g(x,y)=='B' and L(o[x,y])<.35 and all(g(x+i,y+j)=='B' for i in(-1,0,1) for j in(-1,0,1)):
                px[x,y]=h(c1)
                for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                    if L(o[x+dx,y+dy])<.35:px[x+dx,y+dy]=mix(px[x+dx,y+dy],h(c2),.6)
                cnt+=1
                if cnt>=6:break
    elif False:  # (부적 제거)
        best=None
        for y in range(2,hh-6):
            for x in range(2,w-4):
                if all(g(x+i,y+j)=='B' for i in range(4) for j in range(6)):
                    sc=abs(x+2-w*.45)+abs(y+3-hh*.45)
                    if best is None or sc<best[0]:best=(sc,x,y)
        if best:
            _,x0,y0=best
            for j,r in enumerate(TAL):
                for i,ch in enumerate(r):px[x0+i,y0+j]=h({'o':T['ol'],'R':'#dc2626','Y':'#fde047'}[ch])
    return im.resize((w*s,hh*s),Image.NEAREST),im,n
def portrait(k):
    T=TH[k];p=get(pc,IDS[k]);BG=bgmask(p);im=blacken(p,k,BG) if k in KEEP else recolor(p,T,True);px=im.load();o=p.load()
    for y in range(40):
        for x in range(40):
            if (x,y) not in BG and o[x,y][3]>128 and L(o[x,y])<.13:px[x,y]=h(T['ol'])
    if False:
        # (부적 제거)
        for j,r in enumerate(TAL):
            for i,ch in enumerate(r):px[33+i,2+j]=h({'o':T['ol'],'R':'#dc2626','Y':'#fde047'}[ch])
    return im,p
if __name__=='__main__':
    out={};prev=[]
    def uri(im):
        b=io.BytesIO();im.save(b,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
    for k in TH:
        big,sm,orig=sprite(k);pim,p0=portrait(k)
        out[k+'_'+TH[k]['id']]={'spr':uri(big),'por':uri(pim)};prev.append((orig,sm,p0,pim))
    if 'apply' in sys.argv:
        P=R+'dev/assets/skins.js';s=open(P).read();i=s.index('{');j=s.rindex('}');D=json.loads(s[i:j+1]);D.update(out)
        open(P,'w').write(s[:i]+json.dumps(D,ensure_ascii=False)+s[j+1:]);print('applied',list(out))
    m=7;rows=[]
    W=max(sum(x.width*m+20 for x in r[:2])+2*200+40 for r in prev);Hh=sum(max(r[0].height*m,180)+20 for r in prev)
    cv=Image.new('RGBA',(W,Hh),(198,222,160,255));y=0
    for a,b,p0,p1 in prev:
        x=0
        for im in (a,b):
            B=im.resize((im.width*m,im.height*m),Image.NEAREST);cv.paste(B,(x,y),B);x+=B.width+20
        for im in (p0,p1):cv.paste(im.resize((180,180),Image.NEAREST),(x,y));x+=200
        y+=max(a.height*m,180)+20
    cv.save('/home/claude/lg3/prev.png')
