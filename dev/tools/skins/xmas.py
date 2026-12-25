# 시즌 2 4주차 '홀리나이트' 크리스마스 스킨 (번치코·루차불·대짱이·나무킹)
# 팔레트 재매핑 + 위쪽 가장자리에 쌓인 눈(흰 하이라이트) + 반짝이 몇 픽셀. 모자·옷 덧그리기 없음. 초상화 배경은 그대로.
# 색약 배려: 흰 눈/짙은 남색/진홍/금색을 명암 차이로 구분 (빨강+초록 대비 안 씀)
import sys,io,base64,json,re,colorsys,random
from PIL import Image
R='/home/claude/brawlpokemons/'
ns={};exec(open(R+'dev/tools/legend_skins.py').read().split('def uri')[0].replace("ic=open(R+'dev/assets/icons.js').read();pc=open(R+'dev/assets/por.js').read()",""),ns)
ramp=ns['ramp']
ic=open(R+'dev/assets/icons.js').read();pc=open(R+'dev/assets/por.js').read()
def get(s,k):
    m=re.search(r'"%s":\s*"data:image/png;base64,([^"]+)"'%re.escape(k),s);return Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert('RGBA')
def scale_of(im):
    for s in (4,3,2):
        if im.width%s or im.height%s:continue
        n=im.resize((im.width//s,im.height//s),Image.NEAREST)
        if n.resize(im.size,Image.NEAREST).tobytes()==im.tobytes():return s,n
    return 1,im
HX=lambda c:tuple(int(c[i:i+2],16) for i in (1,3,5))+(255,)
NAVY=['#0b1233','#1b2a6b','#3a4fa6','#a9b8ec']
CRIM=['#330611','#7a0f27','#c2203f','#f3a0b2']
GOLD=['#4a3000','#a87400','#f5c84a','#fff6cf']
SNOW=['#56688f','#9cb0d4','#dde7f6','#ffffff']
RNG={'n':(.2,.82),'c':(.12,.68),'g':(.25,.9),'w':(.3,.97)}
RAMP={'n':NAVY,'c':CRIM,'g':GOLD,'w':SNOW}
def bgmask(im):
    # PMD 초상화 배경(하늘색·연두 바닥)만 가장자리에서 채움. 크림색 털(색상 < 58도)은 배경으로 안 봄
    px=im.load();w,h=im.size
    def isbg(c):
        hh,l,ss=colorsys.rgb_to_hls(*[v/255 for v in c[:3]]);return ss>.28 and l>.6 and .16<=hh<=.55
    seen=set();st=[(x,y) for x in range(w) for y in (0,h-1)]+[(x,y) for y in range(h) for x in (0,w-1)]
    while st:
        x,y=st.pop()
        if (x,y) in seen or not(0<=x<w and 0<=y<h) or not isbg(px[x,y]):continue
        seen.add((x,y));st+=[(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
    return seen
def hls(p):return colorsys.rgb_to_hls(*[v/255 for v in p[:3]])
# 색 → 재질 분류 (h: 도, l, s)
def cls_blaziken(h,l,s):
    if s<.3:return 'w'
    if l>.8:return 'w'
    if 30<=h<=62:return 'g' if s>.75 and l<.7 else 'w'   # 부리·발은 금, 크림 깃털은 눈
    if h<25 or h>330:return 'c'
    return 'n'
def cls_hawlucha(h,l,s):
    if s<.15 or l>.85:return 'w'
    if 100<=h<=170:return 'n'
    if 20<=h<=65:return 'g'
    if h>=330 or h<20:return 'c'
    return 'w'
def cls_swampert(h,l,s):
    if s<.15:return 'n' if l<.5 else 'w'
    if 15<=h<=45:return 'g'
    if h<15:return 'c'
    if 180<=h<=260 and s<.32:return 'n'   # 지느러미·꼬리(회청) → 남색
    return 'w'                            # 파란 몸 → 흰 눈
def cls_sceptile(h,l,s):
    if 80<=h<=170:return 'n'
    if 40<=h<80 or 25<=h<40:return 'g'
    if h>=330 or h<25:return 'c'
    return 'w'
TH={'blaziken':('257',cls_blaziken),'hawlucha':('701',cls_hawlucha),'swampert':('260',cls_swampert),'sceptile':('254',cls_sceptile)}
XR={'sceptile':{'n':(.34,.96)}}
NM={'blaziken':'번치코','hawlucha':'루차불','swampert':'대짱이','sceptile':'나무킹'}
def remap(im,cls,skip=(),rng=None):
    RG=dict(RNG,**(rng or {}))
    im=im.copy();px=im.load();w,h=im.size
    cols={}
    for y in range(h):
        for x in range(w):
            p=px[x,y]
            if p[3]<128 or (x,y) in skip:continue
            H,L,S=hls(p)
            if L<.3 and S<.12 or L<.1:continue          # 외곽선·#414141 같은 어두운 선은 그대로
            cols.setdefault(p[:3],cls(H*360,L,S))
    # 재질마다 원래 밝기 범위를 램프 전체에 펼침
    grp={}
    for c,k in cols.items():grp.setdefault(k,[]).append(hls(c)[1])
    mp={}
    for c,k in cols.items():
        ls=grp[k];lo,hi=min(ls),max(ls);L=hls(c)[1]
        a,b=RG[k];t=(a+b)/2+.1 if hi-lo<.05 else a+(b-a)*(L-lo)/(hi-lo)
        mp[c]=ramp(RAMP[k],t)+(255,)
    for y in range(h):
        for x in range(w):
            p=px[x,y]
            if p[:3] in mp and (x,y) not in skip and p[3]>=128:px[x,y]=mp[p[:3]]
    return im,mp
def snow(im,orig,skip,seed,n_spark,big):
    """위가 외곽선/투명인 몸 윗면에 흰 눈, 눈 아래 칸은 연한 눈그늘, 반짝이 몇 개"""
    px=im.load();o=orig.load();w,h=im.size;rnd=random.Random(seed)
    def body(x,y):
        if not(0<=x<w and 0<=y<h) or (x,y) in skip:return False
        p=o[x,y];H,L,S=hls(p);return p[3]>=128 and not(L<.3 and S<.12 or L<.1)
    def empty(x,y):
        if not(0<=x<w and 0<=y<h) or (x,y) in skip:return True
        p=o[x,y];H,L,S=hls(p);return p[3]<128 or (L<.3 and S<.12 or L<.1)
    tops=[(x,y) for y in range(h) for x in range(w) if body(x,y) and empty(x,y-1) and (y<2 or empty(x,y-2) or empty(x,y-1))]
    # 수평에 가까운 윗면만 (좌우 이웃도 윗면)
    T=set(tops);caps=[(x,y) for (x,y) in tops if ((x-1,y) in T and (x+1,y) in T) or ((x-1,y) in T and (x-2,y) in T) or ((x+1,y) in T and (x+2,y) in T)]
    caps=[c for c in caps if c[1]<h*(.5 if big else .7)]
    for (x,y) in caps:
        px[x,y]=HX('#ffffff')
        if body(x,y+1) and rnd.random()<.6:px[x,y+1]=HX('#dde7f6')
    # 반짝이: 몸 안쪽 어두운 칸에 금빛·흰 점
    inner=[(x,y) for y in range(h) for x in range(w) if body(x,y) and all(body(x+i,y+j) for i in(-1,0,1) for j in(-1,0,1)) and hls(px[x,y])[1]<.55]
    rnd.shuffle(inner);done=[]
    for (x,y) in inner:
        if len(done)>=n_spark:break
        if any(abs(x-a)+abs(y-b)<6 for a,b in done):continue
        done.append((x,y));px[x,y]=HX('#fff6cf' if len(done)%2 else '#ffffff')
        if big:
            for q in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
                if body(*q):px[q]=HX('#f5c84a')
    return im
def sprite(k):
    n0=get(ic,TH[k][0]);s,n=scale_of(n0)
    im,_=remap(n,TH[k][1],(),XR.get(k));im=snow(im,n,set(),sum(map(ord,k)),5 if k=='sceptile' else 3,False)
    return im.resize((n.width*s,n.height*s),Image.NEAREST),im,n
def portrait(k):
    p=get(pc,TH[k][0]);BG=bgmask(p)
    im,_=remap(p,TH[k][1],BG,XR.get(k));im=snow(im,p,BG,sum(map(ord,k))*7,3,True)
    cs=set(im.getdata())
    if len(cs)>15:
        # 배경 색은 그대로 두고 몸 색만 줄임
        px=im.load();bgc=set(px[q] for q in BG)
        body=[c for c in cs if c not in bgc];keep=15-len(bgc&cs)
        from collections import Counter
        cnt=Counter(px[x,y] for y in range(40) for x in range(40) if (x,y) not in BG)
        top=[c for c,_ in cnt.most_common()][:keep]
        prot=[HX('#ffffff'),HX('#fff6cf')]
        for c in prot:
            if c in cnt and c not in top:top[-1]=c
        def near(c):return min(top,key=lambda t:sum((a-b)**2 for a,b in zip(c[:3],t[:3])))
        for y in range(40):
            for x in range(40):
                if (x,y) not in BG and px[x,y] not in top:px[x,y]=near(px[x,y])
    return im,p
if __name__=='__main__':
    def uri(im):
        b=io.BytesIO();im.save(b,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
    out={};prev=[]
    for k in TH:
        big,sm,orig=sprite(k);pim,p0=portrait(k)
        print(k,'por colors',len(set(pim.getdata())))
        out[k+'_xmas']={'spr':uri(big),'por':uri(pim)};prev.append((orig,sm,p0,pim))
    if 'apply' in sys.argv:
        P=R+'dev/assets/skins.js';s=open(P).read();i=s.index('{');j=s.rindex('}');D=json.loads(s[i:j+1]);D.update(out)
        open(P,'w').write(s[:i]+json.dumps(D,ensure_ascii=False)+s[j+1:]);print('applied',list(out))
    m=7;import os
    for bgc,fn in (((198,222,160,255),'prev_xmas.png'),((24,28,40,255),'prev_xmas_dark.png')):
        W=max(sum(x.width*m+20 for x in r[:2])+2*200+40 for r in prev);Hh=sum(max(r[0].height*m,180)+20 for r in prev)
        cv=Image.new('RGBA',(W,Hh),bgc);y=0
        for a,b,p0,p1 in prev:
            x=0
            for im in (a,b):
                B=im.resize((im.width*m,im.height*m),Image.NEAREST);cv.paste(B,(x,y),B);x+=B.width+20
            for im in (p0,p1):cv.paste(im.resize((180,180),Image.NEAREST),(x,y));x+=200
            y+=max(a.height*m,180)+20
        os.makedirs('/tmp/claude-0/x',exist_ok=True);cv.save('/tmp/claude-0/x/'+fn)
