from base import *
import json
d1=cv2.imread('p/d1.png');A=I['a'];D=I['d'];meta={}
def sai(n,img,m,borda=9):
  ys,xs=np.where(m>8);g=borda+6;x0,x1,y0,y1=max(0,xs.min()-g),min(1450,xs.max()+g),max(0,ys.min()-g),min(2576,ys.max()+g)
  mm=cv2.GaussianBlur(m,(0,0),.7);cv2.imwrite(f'p/{n}.png',np.dstack([img,mm])[y0:y1,x0:x1])
  b=cv2.GaussianBlur(fecha(tam(m,borda),6),(0,0),1.2);cv2.imwrite(f'p/{n}_b.png',np.dstack([np.full_like(img,250),b])[y0:y1,x0:x1]);meta[n]=[int(x0),int(y0),int(x1-x0),int(y1-y0)]
for n in('caixa','bulbo','armario','espelho','croche','pia','vaso','lixo','tapC','tapP','esponja','shampoo'):sai('a_'+n,A,M['a_'+n])
# gabinete com tampo completo
top=poly([(92,1318),(400,1196),(449,1201),(462,1240),(275,1470),(118,1440)]);gm=menos(U(menos(M['d_gab'],menos(tam(cb,9),top)),top),JL);gi=D.copy();h=tam(cb,7);tp=(h>0)&(top>0)
y,x=np.where(tp);cor=np.array([128,66,28])*np.ones((len(y),1))*(1.0+.12*((x/1450-.15)))[:,None];gi[y,x]=np.clip(cor+np.random.default_rng(1).normal(0,2,(len(y),1)),0,255);gb=cv2.GaussianBlur(gi,(0,0),3);e=(cv2.GaussianBlur((tp*255).astype(np.uint8),(0,0),4)[...,None]/255.);e=e*(1-e)*4;gi=np.where((top>0)[...,None],gi*(1-e)+gb*e,gi).astype(np.uint8)
sai('d_gab',gi,gm)
vm=U(M['d_vaso'],poly([(396,1190),(452,1195),(500,1255),(500,1275),(470,1262),(440,1240),(400,1215)]),poly([(490,1255),(540,1300),(545,1362),(512,1358),(520,1300)]))
vi=cv2.inpaint(D,((vm>0)&(U(tam(M['d_espada'],9),tam(poly([(396,1192),(452,1196),(470,1300),(440,1330),(390,1300)]),6))>0)).astype(np.uint8),9,cv2.INPAINT_TELEA);
f=vi.astype(int);bl=((f[...,0]>f[...,2]-14)&(tam(vm,4)>0)).astype(np.uint8);bl=cv2.dilate(bl,np.ones((9,9)));cc=np.median(D[int(1150*S):int(1180*S),int(420*S):int(445*S)].reshape(-1,3),0)*.9;bs=cv2.GaussianBlur(bl*1.,(0,0),1.5)[...,None];vi=(vi*(1-bs)+cc*bs).astype(np.uint8);sai('d_vaso',vi,vm)
f=d1.astype(int);vd=((M['d_vara']>0)&((f[...,1]>f[...,2]-4)|(f.min(-1)>165))).astype(np.uint8);vd=cv2.dilate(vd,np.ones((5,5)));vv=d1.copy()
xs=np.where(M['d_vara'].max(0)>0)[0];lo=cv2.inpaint(np.where((M['d_vara']>0)[...,None],d1,0).astype(np.uint8),((vd>0)|(M['d_vara']==0)).astype(np.uint8)*(tam(M['d_vara'],3)>0),5,cv2.INPAINT_TELEA);vv[vd>0]=lo[vd>0]
for n in('cuba','torn','papel','espelheira','espada','tapete','prat1','prat2','samam','jiboia','vara','cortina','globo','arandela'):
  im=vv if n=='vara' else d1
  if n=='cuba':im=cv2.inpaint(D,((M['d_torn']>0)&(M['d_cuba']>0)).astype(np.uint8),7,cv2.INPAINT_TELEA)
  sai('d_'+n,im,M['d_'+n])
for n,m in(('jambA',U(JL,JR)),):sai(n,A,m,0);sai('jambD',D,U(tam(JL,-9),JR),0)
meta['cam']=json.load(open('cam.json'));json.dump(meta,open('p/meta.json','w'));del meta['cam']
for n in('a','osso','brilho','a0','d0','d0f','d1'):
  im=A if n=='a' else cv2.imread(f'p/{n}.png');cv2.imwrite(f'p/{n}.jpg',im,[1,95])
T=[]
for n in meta:
  if n[0]=='j':continue
  c=cv2.imread(f'p/{n}.png',-1).astype(np.float32);b=cv2.imread(f'p/{n}_b.png',-1).astype(np.float32);bg=np.full(c.shape[:2]+(3,),(120,90,60),np.float32);
  for l in(b,c):al=l[...,3:]/255;bg=bg*(1-al)+l[...,:3]*al
  k=min(240/bg.shape[1],270/bg.shape[0]);bg=cv2.resize(bg,None,fx=k,fy=k);t=np.zeros((290,240,3),np.uint8);t[:bg.shape[0],:bg.shape[1]]=bg;cv2.putText(t,n,(3,285),0,.5,(255,255,255),1);T.append(t)
while len(T)%9:T.append(T[0]*0)
cv2.imwrite('sheet.jpg',np.vstack([np.hstack(T[i:i+9]) for i in range(0,len(T),9)]))
