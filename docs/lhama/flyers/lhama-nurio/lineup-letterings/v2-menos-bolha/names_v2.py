import sys, numpy as np
from PIL import Image
from scipy import ndimage
from fontvar import load
from groovy import mask, groovy
from bubble import render
F='../fonts-cand/MochiyPopOne-Regular.ttf'
SZ=int(sys.argv[1]); k=SZ/300
names=['FESTA NO BARCO!','ARTHUR ROOTS','ÄTZØK','PHONO KUSH','RE-SURGE','PLANTASY','DIZA']
f=load(F,SZ)
TR={'ÄTZØK':6}
DY,DX,RD=34,4,24
def gen(n):
    tr=TR.get(n,-16)*k
    m,tp,bt=mask(n,f,tr,1.0)
    if 'Ä' in n:
        m0,_,_=mask(n.replace('Ä','A'),f,tr,1.0)
        dots=(m>0.5)&~(m0>0.5); dots[int(tp):]=False
        lab,nl=ndimage.label(dots); dots2=np.zeros_like(dots)
        sizes=ndimage.sum(dots,lab,range(1,nl+1)); keep=[i+1 for i in np.argsort(sizes)[-2:]]; cs=ndimage.center_of_mass(dots,lab,keep); cx=np.mean([c[1] for c in cs])
        yy,xx=np.indices(dots.shape)
        for (cy,cxi) in cs:
            sgn=1 if cxi>cx else -1
            dots2|=(yy-(cy-DY*k))**2+(xx-(cxi+sgn*DX*k))**2<=(RD*k)**2
        g=groovy(m0,tp,bt,-8*k,16*k,2.6,12*k,tmax=1.0)
        g=np.maximum(g,ndimage.gaussian_filter(dots2.astype(np.float32),2*k))
    else:
        g=groovy(m,tp,bt,-8*k,16*k,2.6,12*k,tmax=1.0 if 'Ø' in n else 1.3)
    return render(g,0,12*k)
import pickle; pickle.dump([(n,gen(n)) for n in names],open(f'v2_{SZ}.pkl','wb'))
