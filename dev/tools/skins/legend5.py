# 시즌 2 3주차 팀 테마 스킨: 용암 군단(마그마단 레지락·히드런) / 파도 군단(아쿠아단 레지아이스·마나피) — legend4.py 와 같은 방식
# 마그마단 = 어두운 현무암 몸 + 빛나는 용암 균열 / 아쿠아단 = 밝은 물빛 몸 + 흰 물결 무늬 (색이 아니라 명암·무늬로도 구분)
import sys,io,base64,json,random,colorsys
from PIL import Image
sys.argv+=[]
R='/home/claude/brawlpokemons/'
src=open(R+'dev/tools/legend_skins.py').read()
ns={};exec(src.split('def uri')[0].replace("ic=open(R+'dev/assets/icons.js').read();pc=open(R+'dev/assets/por.js').read()",""),ns)
recolor=ns['recolor'];bgmask=ns['bgmask'];Hx=ns['H']
import re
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
BAS=['#140e0c','#33221d','#55362b','#7f5444']      # 현무암
LAVA=['#6b1206','#c2260f','#f97316','#fde047']     # 용암
EMB=['#3b0a0a','#8b1a12','#dc2626','#fca5a5']      # 불씨 빨강
WAT=['#0b2f66','#1f6fd1','#5cc2f2','#e0f6ff']      # 물
FOAM=['#4f7ea8','#a8dcf5','#effaff','#ffffff']     # 물거품
DEEP=['#0a1c46','#1e3fa0','#3b82f6','#c7dcff']     # 심해 남색
TH={
 'regirock':{'id':'s2','nm':'용암 군단 레지락','ol':'#0a0605','team':'m','p':BAS,'n':LAVA,'s':EMB},
 'heatran':{'id':'s2','nm':'용암 군단 히드런','ol':'#0a0605','team':'m','n':BAS,'p':['#3b0a0a','#8b1a12','#dc2626','#f97316'],'s':LAVA},
 'regice':{'id':'s2','nm':'파도 군단 레지아이스','ol':'#0a1a3a','team':'a','p':WAT,'n':FOAM,'s':DEEP},
 'manaphy':{'id':'s2','nm':'파도 군단 마나피','ol':'#0a1a3a','team':'a','p':WAT,'n':FOAM,'s':DEEP},
}
GOLD=['#5a3a00','#b07d00','#fcd34d','#fff8d6']      # 눈·점 금빛(이목구비 보존)
KEEPY={'regice','manaphy'}   # 노란 눈·점자 무늬는 금빛으로 남김
POV={'regirock':{'n':BAS,'p':BAS,'s':LAVA},'regice':{'p':['#0b2f66','#1f6fd1','#3b9fe0','#b8e4fa']}}
rampf=ns['ramp']
def keepy(k,im,o,skip=()):
    if k not in KEEPY:return
    px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            p=o[x,y]
            if p[3]<128 or (x,y) in skip:continue
            hh,l,sa=colorsys.rgb_to_hls(*[v/255 for v in p[:3]])
            if .1<hh<.2 and sa>.4 and l>.25:px[x,y]=rampf(GOLD,(l-.13)/.8)+(255,)
IDS={'regirock':'377','heatran':'485','regice':'378','manaphy':'490'}
def pattern(im,mask,team,seed,small):
    """mask: 칠할 수 있는 몸 픽셀 집합. 마그마=어두운 칸에 짧은 용암 균열, 아쿠아=밝은 칸에 흰 물결(∽)"""
    px=im.load();rnd=random.Random(seed);done=0;tries=0
    want=4 if small else 5
    while done<want and tries<6000:
        tries+=1;x,y=rnd.choice(mask)
        if team=='m':
            # 대각선 균열 3~4칸 (어두운 현무암 위에만)
            dx=rnd.choice((1,-1));pts=[(x,y),(x+dx,y+1),(x+dx,y+2),(x+2*dx,y+3)]
            if not all(p in MS and L(px[p])<.32 for p in pts):continue
            for i,p in enumerate(pts):px[p]=h(LAVA[3] if i==1 else LAVA[2])
            # 균열 옆 희미한 빛
            for p in pts:
                q=(p[0]+dx,p[1])
                if q in MS and q not in pts and L(px[q])<.32:px[q]=mix(px[q],h(LAVA[1]),.55)
        else:
            # 물결 ∽ : 5칸
            pts=[(x,y+1),(x+1,y),(x+2,y),(x+3,y+1),(x+4,y+1)]
            if not all(p in MS and L(px[p])>.35 for p in pts):continue
            for p in pts:px[p]=h('#ffffff')
            for p in [(x,y+2),(x+3,y+2)]:
                if p in MS:px[p]=mix(px[p],h(WAT[0]),.35)
        done+=1;mask=[m for m in mask if abs(m[0]-x)+abs(m[1]-y)>5]
        if not mask:break
def sprite(k):
    global MS
    T=TH[k];orig=get(ic,IDS[k]);s,n=scale_of(orig)
    im=recolor(n,T);px=im.load();o=n.load();w,hh=im.size
    C={}
    for y in range(hh):
        for x in range(w):
            p=o[x,y];C[x,y]='T' if p[3]<128 else ('O' if L(p)<.13 else 'B')
    g=lambda x,y:C.get((x,y),'T')
    for (x,y),v in C.items():
        if v=='O':px[x,y]=h(T['ol'])
    for (x,y),v in C.items():
        if v!='B':continue
        if (g(x,y-1)=='O' and g(x,y-2)=='T') or (g(x-1,y)=='O' and g(x-2,y)=='T'):px[x,y]=mix(px[x,y],(255,255,255),.3 if T['team']=='a' else .18)
        elif g(x,y+1)=='O' and g(x,y+2)=='T':px[x,y]=mix(px[x,y],(0,0,0),.2)
    keepy(k,im,o)
    MS=set(p for p,v in C.items() if v=='B' and all(g(p[0]+i,p[1]+j)!='T' for i in(-1,0,1) for j in(-1,0,1)))
    pattern(im,sorted(MS),T['team'],sum(map(ord,k)),True)
    return im.resize((w*s,hh*s),Image.NEAREST),im,n
def portrait(k):
    global MS
    T=dict(TH[k],**POV.get(k,{}));p=get(pc,IDS[k]);BG=bgmask(p);im=recolor(p,T,True);px=im.load();o=p.load()
    for y in range(40):
        for x in range(40):
            if (x,y) not in BG and o[x,y][3]>128 and L(o[x,y])<.13:px[x,y]=h(T['ol'])
    # 배경: 마그마단 어두운 적갈색, 아쿠아단 밝은 하늘색
    keepy(k,im,o,BG)
    bgc=h('#3a1410') if T['team']=='m' else h('#9fdcf5')
    for q in BG:px[q]=bgc
    MS=set((x,y) for y in range(1,39) for x in range(1,39) if (x,y) not in BG and o[x,y][3]>128 and L(o[x,y])>=.13 and all((x+i,y+j) not in BG for i in(-1,0,1) for j in(-1,0,1)))
    pattern(im,sorted(MS),T['team'],sum(map(ord,k))*7+1,False)
    # 15색 제한
    q=im.convert('RGB').quantize(15,method=Image.MEDIANCUT).convert('RGBA')
    return q,p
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
    m=7
    W=max(sum(x.width*m+20 for x in r[:2])+2*200+40 for r in prev);Hh=sum(max(r[0].height*m,180)+20 for r in prev)
    cv=Image.new('RGBA',(W,Hh),(198,222,160,255));y=0
    for a,b,p0,p1 in prev:
        x=0
        for im in (a,b):
            B=im.resize((im.width*m,im.height*m),Image.NEAREST);cv.paste(B,(x,y),B);x+=B.width+20
        for im in (p0,p1):cv.paste(im.resize((180,180),Image.NEAREST),(x,y));x+=200
        y+=max(a.height*m,180)+20
    import os;os.makedirs('/home/claude/lg3',exist_ok=True);cv.save('/home/claude/lg3/prev5.png')
