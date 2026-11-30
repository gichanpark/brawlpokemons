from PIL import Image
im=Image.open('por.png').convert('RGBA');q=im.load()
H=lambda s:tuple(int(s[i:i+2],16) for i in (1,3,5))+(255,)
hx=lambda p:'#%02x%02x%02x'%p[:3]
BG={'#eff8b9','#aed3b0','#40bce8'}
seen=set();st=[(x,y) for x in range(40) for y in (0,39)]+[(x,y) for y in range(40) for x in (0,39)]
while st:
    x,y=st.pop()
    if (x,y) in seen or not(0<=x<40 and 0<=y<40) or hx(q[x,y]) not in BG:continue
    seen.add((x,y));st+=[(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
M={'#323238':'#3a0d08','#ffffff':'#fff6c9','#dbded0':'#ffe07a','#afa298':'#ffb02e','#554a44':'#c2401a',
   '#f7e74f':'#fff27a','#cd9546':'#f08a12','#a86c33':'#d9400f','#e16035':'#ffffff','#ab4129':'#d9400f',
   '#40bce8':'#ffd23d','#3852a0':'#a3200f','#373f6f':'#5a0f0a'}
src=im.copy();sq=src.load()
for y in range(40):
    for x in range(40):
        if (x,y) in seen:continue
        c=hx(sq[x,y])
        if c in M:q[x,y]=H(M[c])
# 갈기 끝이 배경으로 닿는 오른쪽 위에 위로 솟는 불꽃 혀 (배경 칸만 덮음)
F={'Y':'#fff27a','O':'#f08a12','R':'#d9400f','o':'#3a0d08'}
def patch(x0,y0,rows):
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            X,Y=x0+i,y0+j
            if ch!='.' and 0<=X<40 and 0<=Y<40 and (X,Y) in seen:q[X,Y]=H(F[ch])
patch(33,6,["..o.",".oRo",".oRo","oOOo","oYOo","oYYo"])
patch(35,0,[".o..","oRo.","oOo.","oOOo","oYOo","oYYo"])
patch(31,24,["..o..",".oRo.","oORo.","oYOo.","oYYOo"])
im.save('sun_por.png');print(len(set(im.getdata())))
