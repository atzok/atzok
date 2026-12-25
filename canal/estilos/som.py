import numpy as np,wave,sys
S=44100;N=S*5;m=np.zeros(N+S);r=np.random.default_rng(1)
def p(t,x,v):i=int(t*S);m[i:i+len(x)]+=v*x[:len(m)-i]
def nota(f,d=.5):t=np.arange(int(d*S))/S;return(np.sin(6.283*f*t)+.35*np.sin(6.283*f*3.93*t)*np.exp(-t*30))*np.exp(-t*8)*np.minimum(1,t*400)
def varre(a,b,d):t=np.arange(int(d*S))/S;f=a*(b/a)**(t/d);return np.sin(6.283*np.cumsum(f)/S)*np.sin(np.pi*t/d)**.6
def sopro(d):n=r.standard_normal(int(d*S));n=np.convolve(n,np.ones(24)/24,'same');return n*np.sin(np.pi*np.arange(len(n))/len(n))**2
h=lambda s:440*2**((s-9)/12)
ac=[[0,4,7,12],[5,9,12,17],[7,11,14,19],[0,4,7,12]]
for i in range(20):
    a=ac[min(3,i//5)];p(i*.25,nota(h(a[[0,2,1,3,2][i%5]])),.17)
    if i%2==0:p(i*.25,nota(h(a[0]-24),.6),.22)
for k in range(6):p(.8+k*.15,nota(190+25*(k%2),.09),.25)
p(1.1,varre(350,950,.2),.22);p(2.2,varre(220,880,.42),.28);p(2.4,sopro(.5),.8)
for i,s in enumerate([12,16,19,24,28]):p(2.5+i*.06,nota(h(s+12),.7),.16)
for t in(2.92,3.68,4.37):p(t,varre(170,60,.14),.45)
for t in(3.25,4.0):p(t,varre(300,620,.2),.16)
m=m[:N];m[-2200:]*=np.linspace(1,0,2200);m=m/abs(m).max()*.7
w=wave.open(sys.argv[1],'wb');w.setparams((1,2,S,0,'NONE',''));w.writeframes((m*32767).astype('<i2').tobytes())
