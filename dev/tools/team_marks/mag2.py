from px2 import frac
from PIL import Image
def line(x0,y0,x1,y1):
    pts=[];dx=abs(x1-x0);dy=-abs(y1-y0);sx=1 if x0<x1 else -1;sy=1 if y0<y1 else -1;e=dx+dy
    while True:
        pts.append((x0,y0))
        if x0==x1 and y0==y1:break
        e2=2*e
        if e2>=dy:e+=dy;x0+=sx
        if e2<=dx:e+=dx;y0+=sy
    return pts
def build(W=31):
    im=Image.open('magma_src.png').convert('RGBA')
    Hh=round(W*153/200)
    F=frac(im,W,Hh,lambda p:p[3]>128)
    M=[[F[j][i]>.5 for i in range(W)] for j in range(Hh)]
    for j in range(Hh):
        for i in range(W//2+1):
            v=M[j][i] or M[j][W-1-i];M[j][i]=M[j][W-1-i]=v
    ins=lambda i,j:0<=i<W and 0<=j<Hh and M[j][i]
    G=[['.' if not M[j][i] else 'D' for i in range(W)] for j in range(Hh)]
    for j in range(Hh):
        for i in range(W):
            if M[j][i] and (j==Hh-1 or any(not ins(i+a,j+b) for a,b in((1,0),(-1,0),(0,1),(0,-1)))):G[j][i]='K'
    for j in range(Hh):
        for i in range(W):
            if G[j][i]=='D' and any(0<=i+a<W and 0<=j+b<Hh and G[j+b][i+a]=='K' for a,b in((1,0),(-1,0),(0,1),(0,-1))):G[j][i]='R'
    # 아치에서 뻗는 붉은 줄 (위·옆), 좌우 대칭
    # 아치 왼쪽 위 모서리 찾기: 가운데 열에서 아래로 내려가 처음 만나는 구멍 위 K
    cx=W//2
    top=next(j for j in range(Hh) if G[j][cx]=='.' and j>Hh//2)
    for (a,b,c,d) in [(cx-2,top-1,round(W*.36),round(Hh*.3)),(cx-4,top+1,round(W*.12),round(Hh*.62))]:
        for (x,y) in line(a,b,c,d):
            for xx in (x,W-1-x):
                if G[y][xx]=='D':G[y][xx]='R'
    return [''.join(r) for r in G]
if __name__=='__main__':print('\n'.join(build()))
