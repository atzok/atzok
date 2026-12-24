from base import *
from cal import proj
def ret(img,face,u0,u1,v0,v1,px=300):
  uu,vv=np.meshgrid(np.arange(u0,u1,1/px),np.arange(v0,v1,1/px))
  X={'L':(0*uu,vv,-uu),'R':(0*uu+W,vv,-uu),'B':(uu,vv,0*uu-D),'F':(uu,0*uu,-vv)}[face];q=proj(P,np.stack([a.ravel() for a in X],1))*S
  return cv2.remap(img,q[:,0].reshape(uu.shape).astype(np.float32),q[:,1].reshape(uu.shape).astype(np.float32),cv2.INTER_LINEAR)
if __name__=='__main__':
  o=[]
  for n,(f,a) in {'B':('B',(0,1.3,0,3.2)),'R':('R',(.2,2.8,0,3.2)),'L':('L',(.0,2.8,0,3.2)),'F':('F',(0,1.3,.2,2.8))}.items():
    r=ret(I['d'],f,*a);r=r if f=='F' else r[::-1]
    r=r.copy();h,w=r.shape[:2]
    for k in range(0,w,30):cv2.line(r,(k,0),(k,12 if k%150 else 30),(0,0,255),2)
    for k in range(0,h,30):
      y=k if f=='F' else h-1-k;cv2.line(r,(0,y),(12 if k%150 else 30,y),(0,0,255),2)
    c=np.zeros((960,w,3),np.uint8);c[:h]=r[:960];o.append(c)
  cv2.imwrite('ret.jpg',np.hstack(o))
