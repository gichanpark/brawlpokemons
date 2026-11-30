# 러브로스 스킨 5종 → dev/assets/skins.js  (저장소 루트에서: python3 dev/tools/skins/enamorus/apply.py)
import os,sys,json,base64,io
R=os.getcwd();H=os.path.dirname(os.path.abspath(__file__))
from PIL import Image
def L(f):
    s=open(f).read();i=s.index('{');j=s.rindex('}');return s,i,j,json.loads(s[i:j+1])
_,_,_,S=L(R+'/dev/assets/icons.js');_,_,_,P=L(R+'/dev/assets/por.js')
dec=lambda u:Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')
os.chdir(H)
for k in('905','10249'):
    im=dec(S[k]);im.resize((im.width//3,im.height//3),Image.NEAREST).save(f'{k}.png')
dec(P['905']).save('por_905.png');dec(P['enamorus_1']).save('por_10249.png')
sys.path.insert(0,H)
from themes import TH
from por import PT
def uri(im):
    b=io.BytesIO();im.save(b,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
s,i,j,D=L(R+'/dev/assets/skins.js')
for k in ('wolha','witch','physio'):
    a=TH[k](0).im;b=TH[k](1).im;p=PT[k](0);p.limit()
    D['enamorus_'+k]={'spr':uri(a.resize((a.width*3,a.height*3),Image.NEAREST)),'f1':uri(b.resize((b.width*3,b.height*3),Image.NEAREST)),'por':uri(p.im)}
open(R+'/dev/assets/skins.js','w').write(s[:i]+json.dumps(D,ensure_ascii=False)+s[j+1:])
for f in ('905.png','10249.png','por_905.png','por_10249.png'):os.remove(f)
print('ok',[k for k in D if k.startswith('enamorus')])
