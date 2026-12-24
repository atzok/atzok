import numpy as np,cv2,json
from scipy.optimize import least_squares
W=1.3
def proj(p,X):
  f,rx,ry,rz,cx,cy,cz=p[:7];R=cv2.Rodrigues(np.array([rx,ry,rz]))[0];Y=(np.atleast_2d(X)-[cx,cy,cz])@R.T
  return np.stack([540+f*Y[:,0]/-Y[:,2],960-f*Y[:,1]/-Y[:,2]],1)
def ln(p,A,B,q):
  a,b=proj(p,[A,B]);d=b-a;return [(d[0]*(y-a[1])-d[1]*(x-a[0]))/np.hypot(*d) for x,y in q]
def res(p):
  H,D=p[7:9];r=[]
  r+=list((proj(p,[[0,H,-D],[W,H,-D],[W,0,-D]])-[[498,507],[789,472],[773,1150]]).ravel())
  r+=ln(p,[0,H,-D],[0,H,-D+.8],[(5,8),(200,210)]);r+=ln(p,[W,H,-D],[W,H,-D+.8],[(905,0),(850,222)])
  r+=ln(p,[W,0,-D],[W,0,-D+.8],[(787,1300),(803,1500),(845,1900)]);r+=ln(p,[0,0,-D],[0,H,-D],[(519,900)]);r+=ln(p,[0,0,-D],[W,0,-D],[(640,1142)])
  r+=[(p[8]-2.8)*2]
  return r
if __name__=="__main__":
  best=None
  for f in(700,900,1100):
    for cz in(.0,.4):
      s=least_squares(res,[f,-.15,.15,0,.8,1.6,cz,2.4,2.8],x_scale=[300,.1,.1,.1,.3,.3,.3,.3,.3])
      if best is None or s.cost<best.cost:best=s
  p=best.x;print('custo',best.cost,np.round(p,3),np.round(res(p),1));json.dump(list(p),open('cam.json','w'))
  i=cv2.imread('d1080.png');H,D=p[7:9]
  def L(A,B,c):
    P=proj(p,[A,B]);cv2.line(i,tuple(int(np.clip(v,-9999,9999)) for v in P[0]),tuple(int(np.clip(v,-9999,9999)) for v in P[1]),c,2)
  for y in np.arange(0,H+.01,.2):L([0,y,-D],[0,y,-1],(0,0,255));L([W,y,-D],[W,y,-.8],(255,0,0))
  for z in np.arange(1,D+.01,.2):L([0,0,-z],[0,H,-z],(0,0,255));L([W,0,-z],[W,H,-z],(255,0,0));L([0,0,-z],[W,0,-z],(0,160,0))
  cv2.imwrite('cal.png',cv2.resize(i,(648,1152)))
