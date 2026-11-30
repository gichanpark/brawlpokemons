from PIL import Image
M={'#070707':'#','#eeeaf6':'W','#424242':'g','#b5adad':'w','#d34f7a':'p','#f479ad':'P','#e35d5b':'R','#c86373':'m','#a74b54':'r','#675d62':'G','#9e303a':'d','#aa2e47':'q','#ffe38c':'Y','#9c8a52':'y','#b15a93':'v'}
def load(f):
    im=Image.open(f).convert('RGBA');q=im.load()
    return [[(M.get('#%02x%02x%02x'%q[x,y][:3],'?') if q[x,y][3] else '.') for x in range(im.width)] for y in range(im.height)]
def region(form,x,y,c):
    if c in '#.':return c
    if c in 'Yy':return 'eye'
    if form==0:
        if c in 'Ww' and y<=9:return 'horn'
        if c in 'Ww' and y<=19:return 'fluff'
        if y>=29 and c in 'Wwg':return 'cloud'
        if c in 'Ppqv':return 'skin'
        if 8<=x<=21 and 11<=y<=19 and c=='g':return 'line'
        return 'cloak'
    else:
        if c in 'Ww' and x<=16 and y<=12:return 'horn'
        if c in 'Ww':return 'cloud'
        if c=='w':return 'cloud'
        if c in 'Ppqv':return 'skin'
        if x<=16 and 12<=y<=25 and c in 'gd' :return 'line'
        if (x>=30 and y>=24) or (y>=26 and x<=27): return 'limb'
        return 'cloak'
