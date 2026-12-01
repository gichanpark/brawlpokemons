from PIL import Image
import base64,io
H=lambda s:tuple(int(s[i:i+2],16) for i in (1,3,5))+(255,)
def mir(L):return [r+r[-2::-1] for r in L]
MAG=[
".....K.........K.....",
"....KRK.......KRK....",
"....KRK.......KRK....",
"...KRDRK.....KRDRK...",
"...KRDDRK.K.KRDDRK...",
"..KRDDDRKKRKKRDDDRK..",
"..KRDDDDRRDRRDDDDRK..",
".KRDDDDDDDDDDDDDDDRK.",
".KRDDRDDDDDDDDDRDDRK.",
".KRDDDRDDDDDDDRDDDRK.",
"KRDDDDDRKKKKKRDDDDDRK",
"KRRRRRRK.....KRRRRRRK",
"KRDDDDRK.....KRDDDDRK",
"KRDDDRK.......KRDDDRK",
"KRRRRRK.......KRRRRRK",
"KKKKKKK.......KKKKKKK"]
AQU=mir([
".........BB",
".........BK",
"........BKW",
"........BKW",
".......BKWW",
".......BKWW",
"....BBBKWWW",
"...BBKKWWWW",
"...BKWWWWWW",
"..BKWWWWKKK",
"..BKWWWKKWW",
"..BKWWWKKWW",
"..BKWWWWKKK",
"..BKKWWWWWW",
".BBBKWWWWWW",
"BBKKKWWWKKK",
"BKWWWWWKKBB",
"BKWWWWWWKB.",
"BKKKWWWWKB.",
"BBBKKWWKKB.",
"..BBBKKKBB."])
MAGS=[
"..K.....K..",
".KRK...KRK.",
".KRDKRKDRK.",
"KRDDDDDDDRK",
"KRDDRKRDDRK",
"KRRRK.KRRRK",
"KRDRK.KRDRK",
"KKKK...KKKK"]
AQUS=mir([
".....B",
"....BK",
"...BKW",
".BBKWW",
"BKKWKK",
"BKWKWW",
"BKWWKK",
"BKKWWW",
"KWWWKK",
"KWWKB.",
"BKKKB."])
PM={'K':'#1f1416','R':'#e3262e','D':'#4f3438'}
PA={'K':'#18202a','W':'#eaf6fd','B':'#4cb3ea'}
def img(L,P):
    im=Image.new('RGBA',(len(L[0]),len(L)));q=im.load()
    for y,r in enumerate(L):
        assert len(r)==len(L[0]),(r,len(r))
        for x,c in enumerate(r):
            if c!='.':q[x,y]=H(P[c])
    return im
OUT={'magma':img(MAG,PM),'aqua':img(AQU,PA),'magma_s':img(MAGS,PM),'aqua_s':img(AQUS,PA)}
def uri(im):
    b=io.BytesIO();im.save(b,'PNG');return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
if __name__=='__main__':
    m=12;ims=list(OUT.values())
    W=sum(i.width*m+30 for i in ims)+400;Hh=max(i.height*m for i in ims)
    c=Image.new('RGBA',(W,Hh+20),(198,222,160,255));x=0
    for i in ims:
        b=i.resize((i.width*m,i.height*m),Image.NEAREST);c.paste(b,(x,0),b);x+=b.width+30
    for n,f in [('magma','magma_src.png'),('aqua','aqua_src.png')]:
        s=Image.open(f).convert('RGBA');s.thumbnail((190,190));c.paste(s,(x,0),s);x+=200
    c.save('marks.png')
    import json;json.dump({k:uri(v) for k,v in OUT.items()},open('marks.json','w'))
