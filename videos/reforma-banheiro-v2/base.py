import cv2,numpy as np,json
S=1450/1080;SH=(2576,1450)
I={n:cv2.resize(cv2.imread(n+'.jpg',1|cv2.IMREAD_IGNORE_ORIENTATION),(1450,2576)) for n in 'ad'}
def poly(*ps):
  m=np.zeros(SH,np.uint8)
  for p in ps:cv2.fillPoly(m,[np.int32(np.array(p)*S*16)],255,cv2.LINE_AA,4)
  return m
def K(n):
  m=np.load(f'k/{n}.npy').astype(np.float32)/255;return (np.clip((m-.35)/.3,0,1)*255).astype(np.uint8)
def tam(m,r):
  k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*abs(r)+1,)*2);return cv2.dilate(m,k) if r>0 else cv2.erode(m,k)
def fecha(m,r):
  k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2);return cv2.morphologyEx(m,cv2.MORPH_CLOSE,k)
U=lambda *a:np.maximum.reduce(a)
menos=lambda a,b:np.minimum(a,255-b)
M={}
M['a_caixa']=U(K('a_caixa'),poly([(373,618),(385,618),(385,634),(373,634)]))
M['a_bulbo']=U(fecha(K('a_bulbo'),6),poly([(545,278),(552,278),(558,322),(542,322)]))
M['a_armario']=poly([(0,578),(148,615),(187,938),(188,962),(68,1006),(0,1008)])
M['a_espelho']=poly([(146,640),(228,660),(258,912),(186,937)])
M['a_croche']=K('a_croche');M['a_shampoo']=fecha(K('a_shampoo'),25);M['a_esponja']=K('a_esponja')
M['a_pia']=U(fecha(K('a_pia'),9),poly([(66,1225),(110,1228),(165,1222),(225,1222),(232,1310),(180,1370),(96,1365)]),M['a_shampoo'],poly([(200,1112),(225,1106),(262,1128),(268,1150),(250,1150),(240,1125),(212,1130),(236,1222),(202,1226)]),poly([(96,1390),(245,1400),(293,1655),(160,1625)]))
M['a_pia']=menos(M['a_pia'],poly([(0,905),(30,1060),(72,1300),(95,1370),(215,1920),(0,1920)]))
M['a_vaso']=fecha(K('a_vaso'),7)
M['a_lixo']=menos(poly([(462,1300),(476,1305),(483,1345),(478,1395),(455,1435),(425,1441),(405,1425),(450,1345)]),M['a_vaso'])
M['a_tapC']=K('a_tapC');M['a_tapP']=K('a_tapP')
P2=lambda *p:poly(list(p))
M['d_globo']=K('d_globo');M['d_arandela']=fecha(K('d_arandela'),9)
M['d_espelheira']=poly([(0,562),(18,561),(243,622),(268,893),(98,953),(30,947),(0,850)])
M['d_cuba']=U(fecha(K('d_cuba'),9),poly([(158,1180),(215,1180),(215,1230),(158,1230)]));M['d_torn']=K('d_torn')
cb=U(M['d_cuba'],M['d_torn'])
M['d_gab']=menos(U(K('d_gab'),poly([(92,1335),(300,1368),(398,1262),(400,1196),(449,1201),(462,1470),(300,1800),(170,1770),(118,1437)])),P2((0,905),(45,1060),(92,1300),(118,1440),(215,1920),(0,1920)))
M['d_papel']=poly([(306,1156),(333,1124),(350,1128),(377,1136),(384,1160),(362,1176),(330,1176)])
M['d_vaso']=U(fecha(K('d_vaso'),7),poly([(382,1108),(432,1066),(478,1072),(480,1190),(500,1180),(500,1255),(470,1250),(450,1228),(448,1202),(396,1196)]))
esp=U(fecha(K('d_espada'),5),poly([(455,1352),(512,1346),(520,1362),(510,1440),(515,1452),(462,1455),(462,1420)]))
M['d_espada']=esp;M['d_vaso']=menos(M['d_vaso'],esp);M['d_vaso']=menos(M['d_vaso'],M['d_gab'])
M['d_tapete']=poly([(545,1466),(792,1518),(780,1532),(805,1919),(424,1919),(530,1490)])
plan=U(K('d_samam'),poly([(518,630),(585,630),(576,662),(530,662)]),poly([(526,478),(534,478),(548,575),(514,575)]))
M['d_samam']=plan
M['d_jiboia']=U(fecha(K('d_jiboia'),4),poly([(741,452),(749,452),(770,595),(716,595)]),poly([(712,640),(768,640),(758,694),(722,694)]),poly([(732,690),(744,690),(746,780),(732,780)]))
M['d_faixa']=poly([(0,484),(403,636),(410,930),(440,935),(40,1075),(0,1000)])
M['d_prat2']=poly([(258,772),(262,700),(276,692),(288,705),(302,712),(306,645),(355,656),(372,730),(385,694),(440,700),(468,740),(466,985),(440,1000),(432,780),(258,784)])
M['d_prat1']=poly([(35,1078),(46,968),(62,960),(92,968),(100,1000),(105,970),(118,962),(140,975),(146,1040),(160,1008),(204,1002),(208,1020),(252,1000),(250,945),(275,945),(288,952),(275,832),(334,829),(352,925),(360,880),(400,840),(436,850),(466,870),(466,1000),(440,1000),(430,930),(42,1132)])
M['d_cortina']=menos(poly([(424,648),(634,648),(638,1275),(612,1275),(600,1190),(500,1180),(478,1190),(478,1072),(446,1066),(436,900)]),U(M['d_vaso'],tam(menos(plan,0*plan),1)))
M['d_vara']=poly([(410,640),(808,610),(818,606),(820,628),(808,626),(412,656)])
JL=poly([(0,905),(30,1060),(72,1300),(95,1370),(135,1500),(217,1920),(0,1920)]);JR=poly([(1080,0),(1064,0),(1052,250),(1026,560),(1003,750),(983,1000),(955,1300),(932,1480),(888,1920),(1080,1920)])
P=np.array(json.load(open('cam.json')));H,D=P[7:9];W=1.3
def raio():
  f=P[0];Rm=cv2.Rodrigues(P[1:4])[0];c=P[4:7];y,x=np.mgrid[0:SH[0],0:SH[1]].astype(np.float32);x=(x+.5)/S;y=(y+.5)/S
  d=np.stack([(x-540)/f,-(y-960)/f,-np.ones_like(x)],-1)@Rm
  T=[];
  for ax,v in((0,0.),(0,W),(1,0.),(1,H),(2,-D)):
    t=(v-c[ax])/d[...,ax];T.append(np.where(t>1e-3,t,1e9))
  T=np.stack(T);s=T.argmin(0);t=T.min(0);X=c+d*t[...,None]
  u=np.where(s<2,-X[...,2],X[...,0]);v=np.where((s==2)|(s==3),-X[...,2],X[...,1]);return s,u,v,t
_l=None
def lama(img,mask,box):
  global _l
  import onnxruntime as o
  if _l is None:_l=o.InferenceSession('m/lama.onnx')
  x0,y0,x1,y1=[int(v*S) for v in box];x0,y0=max(0,x0),max(0,y0);x1,y1=min(1450,x1),min(2576,y1)
  c=img[y0:y1,x0:x1];k=(mask[y0:y1,x0:x1]>10).astype(np.uint8)
  a=cv2.resize(c,(512,512),interpolation=cv2.INTER_AREA)[...,::-1].transpose(2,0,1)[None].astype(np.float32)/255;b=(cv2.resize(k*255,(512,512))>20).astype(np.float32)[None,None]
  r=_l.run(None,{'image':a,'mask':b})[0][0].transpose(1,2,0)[...,::-1];r=r*255 if r.max()<2 else r
  r=cv2.resize(np.clip(r,0,255).astype(np.float32),(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC)
  w=cv2.GaussianBlur(cv2.dilate(k,np.ones((7,7)))*1.,(0,0),2)[...,None];o2=img.copy();o2[y0:y1,x0:x1]=np.clip(c*(1-w)+r*w,0,255);return o2
