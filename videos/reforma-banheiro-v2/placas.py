from base import *
import sys
A,Dp=I['a'],I['d']
rng=np.random.default_rng(3)
def ruido(u,v,f,oct=4,sd=0):
  o=0;am=1
  for i in range(oct):
    g=np.random.default_rng(sd+i).random((256,256)).astype(np.float32);k=f*2**i
    o=o+am*cv2.remap(g,((u*k)%254).astype(np.float32),((v*k)%254).astype(np.float32),cv2.INTER_CUBIC);am*=.55
  return o/2
if __name__=="__main__":
 s,u,v,t=raio();np.savez_compressed('raio.npz',s=s.astype(np.uint8),u=u.astype(np.float32),v=v.astype(np.float32))
 # 1 banheiro velho vazio
 if 'a' in sys.argv[1]:
   mk=tam(U(*[M[k] for k in M if k.startswith('a_')],poly([(403,752),(444,748),(444,1060),(408,1070)]),poly([(365,1090),(385,1082),(412,1100),(415,1135),(370,1135)]),poly([(445,632),(490,640),(530,690),(530,745),(480,765),(440,750)]),poly([(785,725),(905,725),(905,800),(785,775)]),poly([(608,1270),(650,1275),(650,1290),(608,1285)])),9)
   mk=menos(mk,U(JL,JR));x=A.copy()
   # trocar batentes por cor vizinha nao precisa: ficam no lugar
   x=lama(x,mk,(480,200,620,420));x=lama(x,mk,(780,640,920,860));x=lama(x,mk,(0,520,560,1080));x=lama(x,mk,(60,1000,860,1920));x=lama(x,tam(M['a_caixa'],10),(280,520,560,820))
   cv2.imwrite('p/a0.png',x)
 if 'd' in sys.argv[1]:
   # sem janela no fundo
   jn=menos(poly([(578,570),(736,566),(738,785),(578,785)]),tam(U(M['d_jiboia'],M['d_vara']),2));jn=menos(jn,tam(M['d_samam'],1))
   x=lama(Dp,jn,(480,480,800,860));cv2.imwrite('p/d1.png',x)
   ob=tam(U(*[M[k] for k in M if k.startswith('d_')]),9);ob=menos(ob,U(JL,JR))
   y=x.copy();y=lama(y,ob,(480,200,640,460));y=lama(y,ob,(400,430,830,1300));y=lama(y,ob,(0,430,560,1160));y=lama(y,ob,(60,1040,860,1920));cv2.imwrite('p/d0l.png',y)
