import sys
from PIL import Image
from reg import load
H=lambda s:tuple(int(s[i:i+2],16) for i in (1,3,5))+(255,)
OL='#070707'
ORIG={'#':OL,'W':'#eeeaf6','g':'#424242','w':'#b5adad','p':'#d34f7a','P':'#f479ad','R':'#e35d5b','m':'#c86373','r':'#a74b54','G':'#675d62','d':'#9e303a','q':'#aa2e47','Y':'#ffe38c','y':'#9c8a52','v':'#b15a93'}
def region(fo,x,y,c):
    if c in '#.':return c
    if c in 'Yy':return 'eye'
    if fo==0:
        if c in 'Ww' and y<=9:return 'horn'
        if c in 'Ww' and y<=19:return 'fluff'
        if y>=29 and c in 'Wwg':return 'cloud'
        if c in 'Ppqv':return 'skin'
        if 8<=x<=21 and 11<=y<=19 and c=='g':return 'line'
        return 'cloak'
    if c in 'Ww' and x<=16 and y<=12:return 'horn'
    if c in 'Ww' and 7<=x<=14 and 13<=y<=21:return 'fluff'
    if c in 'Ww':return 'cloud'
    if c in 'Ppqv':return 'skin'
    if x<=16 and 12<=y<=25 and c in 'gd':return 'line'
    if (x>=30 and y>=24) or (y>=26 and x<=27):return 'limb'
    return 'cloak'
TONE={'cloak':{'m':0,'G':1,'g':2,'R':3,'r':4,'d':5,'w':1,'W':0},'skin':{'P':0,'p':1,'v':1,'q':2},
 'horn':{'W':0,'w':1},'fluff':{'W':0,'w':1},'cloud':{'W':0,'w':1,'g':2},'eye':{'Y':0,'y':1},
 'limb':{'P':0,'R':1,'r':2,'d':2,'g':3,'G':3,'m':1}}
class S:
    def __init__(s,fo,top=0,left=0,right=0):
        s.fo=fo;s.g=load(['905.png','10249.png'][fo]);s.top=top;s.left=left
        h=len(s.g);w=len(s.g[0]);s.w=w;s.h=h
        s.im=Image.new('RGBA',(w+left+right,h+top));s.q=s.im.load()
        for y in range(h):
            for x in range(w):
                c=s.g[y][x]
                if c!='.':s.P(x,y,ORIG[c])
    def reg(s,x,y):
        if 0<=y<s.h and 0<=x<s.w:return region(s.fo,x,y,s.g[y][x])
    def P(s,x,y,c):
        X,Y=x+s.left,y+s.top
        if 0<=X<s.im.width and 0<=Y<s.im.height:s.q[X,Y]=(0,0,0,0) if c=='_' else H(c)
    def recolor(s,pal,fn=None):
        for y in range(s.h):
            for x in range(s.w):
                c=s.g[y][x];r=region(s.fo,x,y,c)
                if fn:
                    n=fn(x,y,c,r)
                    if n:s.P(x,y,n);continue
                if r in pal and c in TONE.get(r,{}):
                    t=TONE[r][c];L=pal[r]
                    if t<len(L) and L[t]:s.P(x,y,L[t])
    def patch(s,x0,y0,rows,pal):
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch!='.':s.P(x0+i,y0+j,'_' if ch=='_' else pal[ch])
    def up(s,m):return s.im.resize((s.im.width*m,s.im.height*m),Image.NEAREST)
