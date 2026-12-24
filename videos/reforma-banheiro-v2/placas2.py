from base import *
from placas import ruido
A,Dp=I['a'].astype(np.float32),I['d'].astype(np.float32);z=np.load('raio.npz');s,u,v=z['s'],z['u'],z['v']
a0=cv2.imread('p/a0.png').astype(np.float32)
J=U(JL,JR);Jf=J[...,None]/255.;Jd=U(tam(JL,-9),JR);Jdf=cv2.GaussianBlur(Jd,(0,0),1)[...,None]/255.
def baixa(img,valid,sig=70):
  sc=.125;f=cv2.resize(img*valid[...,None],None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);w=cv2.resize(valid.astype(np.float32),None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
  o=0*f;W0=0*w
  for g,k in((sig*sc,1),(sig*sc*4,.02),(sig*sc*12,.0005)):o+=k*cv2.GaussianBlur(f,(0,0),g);W0+=k*cv2.GaussianBlur(w,(0,0),g)
  return cv2.resize(o/(W0[...,None]+1e-9),(1450,2576),interpolation=cv2.INTER_CUBIC)
def linha(c,pitch,off,larg):
  d=np.abs((c-off+pitch/2)%pitch-pitch/2);g=np.abs(np.gradient(c)[0])+np.abs(np.gradient(c)[1]);return np.clip((larg/2-d)/(g+1e-6)+.5,0,1)
cel=lambda c,p,o:np.floor((c-o)/p).astype(int)
rnd=lambda i,j,k:np.random.default_rng(k).random((97,89))[i%97,j%89]
ob=tam(U(*[M[k] for k in M if k.startswith('d_')],poly([(570,565),(740,560),(742,790),(570,790)]),poly([(410,630),(470,630),(470,1290),(410,1290)]),poly([(404,985),(432,985),(432,1040),(404,1040)])),8);ob=U(ob,np.where((s==0)&(v<1.62)&(u<2.05),255,0).astype(np.uint8),tam(J,14)*(s==0),poly([(400,1150),(645,1148),(600,1290),(600,1390),(545,1480),(430,1919),(150,1919),(150,1500)])*(s==2),poly([(770,560),(822,560),(822,735),(790,735)]),poly([(640,690),(700,690),(700,790),(640,790)]));ob=menos(ob,Jd)
val=((ob==0)&(tam(J,14)==0))
esq,dir_,ch,tt,fd=[s==i for i in range(5)]
syn=Dp.copy()
for m,(pu,ou,pv,ov),gc in((esq,(.2207,.323,.224,.96),(196,205,214)),(fd,(.227,.843,.247,1.183),(88,128,196))):
  low=baixa(Dp,(val&m).astype(np.float32),60);luz=low*(1.03 if m is esq else 1.06)
  r=rnd(cel(u,pu,ou),cel(v,pv,ov),5 if m is esq else 6)[...,None];fu=((u-ou)/pu)%1;t=luz*(.985+.03*r)*(1+.018*(fu[...,None]-.5));t*=1+.02*(ruido(u,v,6)[...,None]-.9)
  g=np.maximum(linha(u,pu,ou,.007),linha(v,pv,ov,.007))[...,None]*.8;t=t*(1-g)+np.array(gc)*(luz.mean(-1,keepdims=True)/225)*g
  syn[m]=t[m]
# piso: ladrilho real repetido
from ret import ret
pu,ou,pv,ov=.433,.893,.462,.70
tl=ret(I['d'],'F',ou+.012,ou+pu-.03,ov+.02,ov+pv-.02,600).astype(np.float32);tl=tl/cv2.GaussianBlur(tl,(0,0),60)
i,j=cel(u,pu,ou),cel(v,pv,ov);fu=((u-ou)/pu)%1;fv=((v-ov)/pv)%1;q=(rnd(i,j,8)*4).astype(int);fu=np.where(q&1,1-fu,fu);fv=np.where(q&2,1-fv,fv)
tx=cv2.remap(tl,(fu*(tl.shape[1]-1)).astype(np.float32),(fv*(tl.shape[0]-1)).astype(np.float32),cv2.INTER_LINEAR)
low=baixa(Dp,(val&ch).astype(np.float32),70);t=tx*low*(.94+.12*rnd(i,j,9)[...,None]);g=np.maximum(linha(u,pu,ou,.013),linha(v,pv,ov,.013))[...,None]*.75;t=t*(1-g)+low*np.array([1.05,.98,.86])*g;syn[ch]=t[ch]
teto=cv2.imread('p/d0l.png').astype(np.float32);syn[tt]=teto[tt]
w=cv2.GaussianBlur(ob.astype(np.float32)/255,(0,0),4)[...,None];d0=np.clip(Dp*(1-w)+syn*w,0,255);d0=d0*(1-Jdf)+Dp*Jdf

f=cv2.GaussianBlur(d0,(0,0),1.2);vg=((f[...,1]>f[...,2]+1)&(f[...,1]>f[...,0]+6)).astype(np.uint8)*255;vg=np.minimum(vg,poly([(640,560),(870,560),(870,900),(640,900)]));vg=menos(tam(vg,7),Jd)
from base import lama
d0=lama(np.clip(d0,0,255).astype(np.uint8),vg,(600,520,900,940)).astype(np.float32);d0=d0*(1-Jdf)+Dp*Jdf
cv2.imwrite('p/d0.png',d0)
# faixa azul
fx=(esq&(u<1.487)&(v>1.565)&(v<2.508));fa=cv2.GaussianBlur(fx.astype(np.float32),(0,0),1.1)[...,None];luz=baixa(Dp,(val&esq).astype(np.float32),60).mean(-1,keepdims=True)/215
d0f=d0*(1-fa)+np.clip(np.array([148,72,24])*luz*(1+.05*(ruido(u,v,9)[...,None]-.9)),0,255)*fa;d0f=d0f*(1-Jdf)+Dp*Jdf;cv2.imwrite('p/d0f.png',d0f)
# depois final sem janela no fundo
fg=tam(U(M['d_jiboia'],M['d_samam'],M['d_vara']),1);jn=menos(poly([(566,556),(745,552),(747,792),(634,792),(634,644),(566,650)]),U(fg,M['d_cortina']));wj=cv2.GaussianBlur(jn.astype(np.float32)/255,(0,0),1.5)[...,None]
d1=Dp*(1-wj)+syn*wj
cj=menos(poly([(552,655),(636,655),(636,790),(552,790)]),fg);cj=cj*0;wc=cv2.GaussianBlur(cj.astype(np.float32)/255,(0,0),3)[...,None];sh=np.roll(Dp,-int(140*S),0);d1=d1*(1-wc)+(sh*1.02)*wc;cv2.imwrite('p/d1.png',np.clip(d1,0,255))
# parede no osso
lum=baixa(a0.mean(-1,keepdims=True).repeat(3,-1),(J==0).astype(np.float32),55).mean(-1,keepdims=True)/150;lum=np.clip(lum,.55,1.5)
n=ruido(u+s*3,v,3,5)[...,None];n2=ruido(u*1.0+7,v+s,22,3,9)[...,None];cim=np.array([150,164,174])*(.8+.3*n)*(.86+.17*n2)
bh,bw=.075,.21;row=np.floor(v/bh);uo=u+(row%2)*bw/2;fg2=np.maximum(linha(v,bh,0,.012),linha(uo,bw,0,.012))[...,None];rb=rnd(cel(uo,bw,0),row.astype(int),11)[...,None]
tj=(np.array([62,92,170])*(.72+.5*rb)*(.8+.25*n2))*(1-fg2)+np.array([140,152,160])*fg2
mk=np.clip((ruido(u*.8+s*5.3,v*.8,1.6,4,21)-.545)*22,0,1)[...,None]*(s!=2)[...,None]
borda=np.clip(1-np.abs(mk-.5)*2,0,1);par=cim*(1-mk)+tj*mk;par*=1-.35*borda
osso=a0.copy();pm=~tt;osso[pm]=(par*lum)[pm]
jw=poly([(443,560),(502,574),(502,868),(462,868),(446,700)])[...,None]/255.;osso=osso*(1-jw)+a0*jw
osso=osso*(1-Jf)+A*Jf;cv2.imwrite('p/osso.png',np.clip(osso,0,255))
# piso brilhante
br=osso.copy();ref=cv2.GaussianBlur(np.roll(osso[::-1],900,0),(0,0),9);
pb=(np.array([196,206,212])*np.clip(lum,.6,1.25)*(.97+.05*n))*.72+ref*.28;br[ch]=pb[ch];br=br*(1-Jf)+A*Jf;br=np.clip(br,0,255)
cv2.imwrite('p/brilho.png',br.astype(np.uint8))
cv2.imwrite('ver.jpg',np.hstack([cv2.resize(cv2.imread(f'p/{n}.png'),(480,853)) for n in('osso','brilho','d0','d0f','d1')]))
