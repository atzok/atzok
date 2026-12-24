import cv2,numpy as np,onnxruntime as ort
s=ort.InferenceSession('depth.onnx')
for n,f in(('a','../v2/a.jpg'),('d','../v2/d.jpg')):
  i=cv2.imread(f,1|cv2.IMREAD_IGNORE_ORIENTATION);x=cv2.resize(i,(518,924))[...,::-1]/255.;x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
  z=s.run(None,{s.get_inputs()[0].name:x})[0].squeeze();z=(z-z.min())/(z.max()-z.min())
  z=cv2.GaussianBlur(cv2.resize(z,(540,960),interpolation=cv2.INTER_CUBIC),(0,0),5);np.save(n+'z.npy',z.astype(np.float32))
  g=cv2.resize(i,(2160,3840),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);b=cv2.GaussianBlur(g,(0,0),2.2);g=np.clip(g+.3*(g-b),0,255).astype(np.uint8);cv2.imwrite(n+'.png',g)
  cv2.imwrite(n+'zv.jpg',z*255)
d=cv2.imread('d.png');cv2.imwrite('ver.jpg',np.hstack([cv2.resize(d[850:1850,950:1750],(800,1000)),cv2.resize(cv2.imread('azv.jpg'),(562,1000)),cv2.resize(cv2.imread('dzv.jpg'),(562,1000))]))
