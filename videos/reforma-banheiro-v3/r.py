import cv2,numpy as np,json,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1);W,H=1080,1920
I={k:cv2.imread(k+'.png') for k in 'ad'}
Z=np.clip(.5*(np.load('az.npy')+np.load('dz.npy')),0,.45)/.45
words=json.load(open('words.json'))
cl=lambda x,a=0.,b=1.:min(b,max(a,x));P=lambda t,a,d:cl((t-a)/d);ss=lambda k:k*k*k*(k*(6*k-15)+10);lerp=lambda a,b,k:a+(b-a)*k
gy,gx=np.mgrid[0:H,0:W].astype(np.float32)
# corte: t0, foto, camera inicio (x,y,zoom), camera fim, paralaxe (px,py), passagem (t,duracao,angulo) ou None
C=[
(0,'a',(415,730,2.45),(405,705,2.8),(12,0),None),
(4.2,'a',(540,960,1.0),(540,965,1.07),(-10,0),None),
(7.66,'a',(554,470,1.75),(554,440,2.0),(8,6),None),
(10.3,'a',(290,480,2.0),(330,560,2.1),(-10,4),None),
(12.28,'a',(200,790,2.0),(185,800,2.3),(12,0),None),
(15.3,'a',(600,930,1.5),(610,960,1.75),(-10,4),None),
(17.78,'a',(540,960,1.12),(540,960,1.0),(6,0),None),
(19.95,'a',(420,900,2.0),(425,880,2.15),(10,0),(20.85,.95,-90)),
(21.8,'a',(640,1440,1.75),(640,1400,1.9),(8,6),(25.35,1.5,-90)),
(27.5,'a',(850,860,1.9),(860,820,2.05),(-12,0),(30.45,1.6,180)),
(33.0,'a',(500,860,1.75),(505,1080,1.85),(9,5),(34.6,.95,90)),
(36.15,'a',(290,770,1.75),(275,770,1.85),(12,0),(37.2,1.3,0)),
(38.68,'a',(300,1420,1.75),(300,1400,1.85),(-10,0),(38.75,1.0,-90)),
(40.0,'d',(255,1250,2.25),(250,1235,2.55),(10,6),None),
(42.92,'d',(200,770,2.0),(190,760,2.15),(10,0),None),
(44.12,'d',(330,850,2.1),(230,980,2.1),(-12,0),None),
(47.85,'a',(560,950,1.65),(550,940,1.8),(12,0),(48.3,1.4,0)),
(51.58,'d',(655,1150,2.0),(664,1170,2.5),(8,6),None),
(54.4,'d',(520,1330,1.9),(560,1290,1.8),(-12,0),None),
(56.88,'a',(554,400,2.1),(554,400,2.2),(6,6),None),
(57.68,'d',(554,400,2.2),(554,430,2.0),(-8,6),None),
(58.4,'d',(170,640,2.0),(190,660,2.1),(10,0),None),
(60.0,'d',(560,640,2.1),(690,660,2.1),(12,0),None),
(62.55,'d',(540,900,1.35),(540,960,1.0),(8,0),None),
(67.0,'d',(425,745,2.3),(415,730,2.45),(12,0),(67.05,.75,-90)),
(68.7,)]
def crop(cam,par,k,zz=[None]):
  x,y,z=cam;hx,hy=540/z,960/z;x=cl(x,hx,1080-hx);y=cl(y,hy,1920-hy);sx=x+(gx-539.5)/z;sy=y+(gy-959.5)/z
  d=cv2.remap(Z,sx/2,sy/2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)-.35;q=lerp(-1,1,k)/z*1.5
  return sx,sy,sx+d*par[0]*q,sy+d*par[1]*q
def pega(n,m):return cv2.remap(I[n],np.clip(m[2]*2+.5,0,2159),np.clip(m[3]*2+.5,0,3839),cv2.INTER_LINEAR).astype(np.float32)
gau=lambda sx,sy,x,y,r:np.exp(-((sx-x)**2+(sy-y)**2)/(2*r*r))[...,None]
F={};LEG={}
def fonte(s):
  if s not in F:F[s]=ImageFont.truetype('anton.ttf',s)
  return F[s]
def texto(s,sz,cor=(255,217,0),br=None,stroke=None):
  k=(s,sz,cor);
  if k in LEG:return LEG[k]
  f=fonte(sz);st=stroke or round(sz*.085);l,t,r,b=f.getbbox(s,stroke_width=st);p=50;im=Image.new('RGBA',(r-l+2*p,b-t+2*p),(0,0,0,0));o=(p-l,p-t)
  sh=Image.new('RGBA',im.size,(br or (0,0,0))+(0,));ImageDraw.Draw(sh).text((o[0],o[1]+(0 if br else 6)),s,font=f,fill=(br or (0,0,0))+(255 if br else 150,),stroke_width=st+(5 if br else 0),stroke_fill=(br or (0,0,0))+(255 if br else 150,));sh=sh.filter(ImageFilter.GaussianBlur(14 if br else 9))
  im=Image.alpha_composite(sh,im);n=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(n).text(o,s,font=f,fill=cor+(255,),stroke_width=st,stroke_fill=((10,30,74) if br else (0,0,0))+(255,));LEG[k]=np.array(Image.alpha_composite(im,n));return LEG[k]
def cola(im,s,x,y,a=1,z=1):
  if z!=1:s=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR)
  h,w=s.shape[:2];x0,y0=round(x-w/2),round(y-h/2);X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h);s=s[Y0-y0:Y1-y0,X0-x0:X1-x0].astype(np.float32);al=s[...,3:]/255*a;im[Y0:Y1,X0:X1]=im[Y0:Y1,X0:X1]*(1-al)+s[...,2::-1]*al
def seta(im,a,b,k):
  if k<=0:return
  a=np.array(a,float);b=np.array(b,float);m=(a+b)/2;a2=m+(a-m)*k;b2=m+(b-m)*k;d=(b-a)/np.linalg.norm(b-a);n=np.array([-d[1],d[0]]);i=np.clip(im,0,255).astype(np.uint8);pt=lambda p:tuple(int(v*16) for v in p)
  for c,w in(((0,0,0),17),((0,217,255),9)):
    cv2.line(i,pt(a2),pt(b2),c,w,cv2.LINE_AA,4)
    for p,s in((a2,1),(b2,-1)):
      for q in(1,-1):cv2.line(i,pt(p),pt(p+s*d*30+q*n*22),c,w,cv2.LINE_AA,4)
  im[:]=i
def quadro(t):
  i=0
  while t>=C[i+1][0]:i+=1
  c=C[i];k=P(t,c[0],C[i+1][0]-c[0]);e=lerp(k,ss(k),.35);cam=[lerp(a,b,e) for a,b in zip(c[2],c[3])]
  if c[0]==62.55:e=1-(1-k)**3;cam=[lerp(a,b,e) for a,b in zip(c[2],c[3])]
  m=crop(cam,c[4],k);sx,sy=m[0],m[1];w=c[5]
  if w and t>=w[0]:
    q=P(t,w[0],w[1]);o='a' if c[1]=='d' else 'd'
    if q>=1:im=pega(o,m)
    else:
      an=np.deg2rad(w[2]);dx,dy=np.cos(an),np.sin(an);R=abs(dx)*W/2+abs(dy)*H/2;s=105;pos=lerp(-R-s,R+s,ss(q));u=(gx-W/2)*dx+(gy-H/2)*dy-pos;al=np.clip(.5-u/(2*s),0,1);al=(al*al*(3-2*al))[...,None]
      im=pega(c[1],m)*(1-al)+pega(o,m)*al;im+=np.exp(-(u/80)**2)[...,None]*np.array([95,150,190])*.3*np.sin(np.pi*q)
  else:im=pega(c[1],m)
  # luz
  if c[0]==7.66:
    v=P(t,7.95,.6)*(.93+.07*np.sin(t*23)*np.sin(t*7.3)) if not 8.0<t<8.12 else .35;L=.13+1.0*gau(sx,sy,554,390,150)+.22*gau(sx,sy,554,520,330);im=im*(1-v)+im*L*np.array([.8,.97,1.08])*v
  if c[0]==17.78:
    n=1. if t<18.62 else(.25 if t<18.70 else .85 if t<18.80 else .3 if t<18.88 else lerp(.7,.13,ss(P(t,18.88,.55))));im*=n
  if c[0]==19.95:im*=lerp(.13,1,ss(P(t,19.95,.5)))
  if c[0]==47.85 and t>48.9:
    v=ss(P(t,48.9,1.7));g=gau(sx,sy,560,lerp(740,900,P(t,49,2.6)),190);im=im*(1-v)+v*(im*np.array([.46,.66,.98])*(.62+.55*g)+g*np.array([18,95,185])*.62)
  if c[0]==57.68:
    v=ss(P(t,57.88,.28));L=lerp(.2,1,v);g=gau(sx,sy,556,355,170);im=im*(L if v>=1 else L*np.array([lerp(1.25,1,v),1,lerp(.8,1,v)]))+g*np.array([90,165,215])*.3*v*(1-.75*P(t,58.1,.3))
    if v<1:im*=1-.75*(1-v)*gau(sx,sy,556,365,40)
  if c[0]==58.4:
    v=ss(P(t,59.2,.35));g=gau(sx,sy,150,580,190);im=im*(lerp(.5,1,v)*(1-.35*(1-v)*g))+g*np.array([60,130,185])*.14*v
  if c[0]==62.55:
    im*=lerp(.72,1,ss(P(t,62.55,.9)));v=np.sin(np.pi*P(t,62.6,1.1));im+=gau(sx,sy,556,355,260)*np.array([80,150,200])*.25*v
    if 63.3<t<64.6:
      q=P(t,63.3,1.3);x=W*.94*np.sin(np.pi*q)**.8;A=pega('a',m);al=np.clip(x-gx,0,1)[...,None];im=im*(1-al)+A*al;l=np.exp(-((gx-x)/9)**2)[...,None]*.35+np.clip(3.5-abs(gx-x),0,1)[...,None];im=im*(1-np.clip(l,0,1))+255*np.clip(l,0,1)
  # acabamento
  hl=cv2.resize(np.clip(im,0,255).astype(np.uint8),(270,480),interpolation=cv2.INTER_AREA).astype(np.float32);hl=cv2.GaussianBlur(np.clip(hl-205,0,50)*2.4,(0,0),14);im=im+cv2.resize(hl,(W,H))*.16
  vg=1-.26*np.clip((((gx-540)/760)**2+((gy-930)/1250)**2)-.25,0,1)[...,None];im*=vg
  g=np.random.default_rng(int(t*30)).normal(0,2.2,(H//2,W//2)).astype(np.float32);im+=cv2.resize(g,(W,H))[...,None]
  if 4.4<t<7.66:
    a=1-P(t,7.35,.2);b=im.copy() if a<1 else None;ex=lambda k:1-(1-k)**3
    seta(im,(385,905),(800,905),ex(P(t,4.45,.5)));seta(im,(755,1200),(822,1760),ex(P(t,5.2,.5)))
    for s,x,y,t0 in(('~1,30 m',592,820,4.6),('~2,80 m',590,1310,5.4)):
      if t>t0:cola(im,texto(s,88,(255,255,255),(42,140,255),5),x,y,P(t,t0,.2))
    if a<1:im=im*a+b*(1-a)
  for j,(wd,s0,s1,_) in enumerate(words):
    n=words[j+1][1] if j+1<len(words) else s1+.3
    if s0-.03<=t<min(n-.03,s1+.4):
      tx=wd.upper().strip('.,:;');sz=104;l=fonte(sz).getlength(tx);sz=int(sz*min(1,860/l));cola(im,texto(tx,sz),540,1525,1,1+.1*(1-P(t,s0-.03,.1))**3);break
  return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':
  if sys.argv[1]=='t':
    for t in sys.argv[2:]:cv2.imwrite(f'fr/t_{float(t):05.2f}.jpg',quadro(float(t)),[1,94])
  else:
    a,n=map(int,sys.argv[2:4])
    for i in range(a,2058,n):
      o=f'fr/f_{i:05d}.jpg'
      if not os.path.exists(o):cv2.imwrite(o[:-4]+'.tmp.jpg',quadro(i/30),[1,95]);os.rename(o[:-4]+'.tmp.jpg',o)
