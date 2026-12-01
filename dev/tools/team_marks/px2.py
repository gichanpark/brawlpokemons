from PIL import Image
import sys
H=lambda s:tuple(int(s[i:i+2],16) for i in (1,3,5))+(255,)
def frac(im,W,H_,f):
    w,h=im.size;q=im.load();out=[[0]*W for _ in range(H_)]
    for j in range(H_):
        for i in range(W):
            x0,x1=int(i*w/W),max(int(i*w/W)+1,int((i+1)*w/W));y0,y1=int(j*h/H_),max(int(j*h/H_)+1,int((j+1)*h/H_))
            n=c=0
            for y in range(y0,y1):
                for x in range(x0,x1):n+=1;c+=f(q[x,y])
            out[j][i]=c/n
    return out
def aqua(W,Hh,thr=.5):
    im=Image.open('aqua_src.png').convert('RGBA')
    isW=lambda p:p[3]>128 and sum(p[:3])>500
    F=frac(im,W-4,Hh-4,isW)
    G=[['.']*W for _ in range(Hh)]
    for j in range(Hh-4):
        for i in range(W-4):
            if F[j][i]>thr:G[j+2][i+2]='W'
    for _ in range(2):
        add=[]
        for j in range(Hh):
            for i in range(W):
                if G[j][i]!='.':continue
                nb=[G[j+b][i+a] for a in(-1,0,1) for b in(-1,0,1) if 0<=j+b<Hh and 0<=i+a<W]
                if _==0 and 'W' in nb:add.append((i,j,'K'))
                if _==1 and 'K' in nb:add.append((i,j,'B'))
        for i,j,c in add:G[j][i]=c
    return [''.join(r) for r in G]
def magma(W,Hh,thr=.45):
    im=Image.open('magma_src.png').convert('RGBA')
    isIn=lambda p:p[3]>128 and not(p[0]+p[1]+p[2]<110)
    isR=lambda p:p[3]>128 and p[0]>150 and p[1]<90
    F=frac(im,W-2,Hh-2,isIn);R=frac(im,W-2,Hh-2,isR)
    G=[['.']*W for _ in range(Hh)]
    for j in range(Hh-2):
        for i in range(W-2):
            if F[j][i]>thr:G[j+1][i+1]='R' if R[j][i]>.28 else 'D'
    add=[]
    for j in range(Hh):
        for i in range(W):
            if G[j][i]=='.' and any(0<=j+b<Hh and 0<=i+a<W and G[j+b][i+a]!='.' and G[j+b][i+a]!='K' for a in(-1,0,1) for b in(-1,0,1)):add.append((i,j))
    for i,j in add:G[j][i]='K'
    return [''.join(r) for r in G]
if __name__=='__main__':
    W=int(sys.argv[1])
    print('\n'.join(magma(W,round(W*153/200)+1)));print()
    print('\n'.join(aqua(W,W)))
