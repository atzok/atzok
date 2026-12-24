import json,subprocess,numpy as np,sys
SR=44100
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
def proc(m,maxgap):
  out=[];words=[];T=0
  for b in range(9):
    x=load(f'aud/{m}_{b}.mp3');a=json.load(open(f'aud/{m}_{b}.json'))
    h=441;n=len(x)//h;e=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1));e=np.convolve(e,np.ones(3)/3,'same')
    q=e<max(.008,e.max()*.035);keep=np.ones(n,bool);i=0
    while i<n:
      if q[i]:
        j=i
        while j<n and q[j]:j+=1
        g=int((.02 if i==0 or j==n else maxgap)*100)
        if j-i>g: keep[i+g//2:j-(g-g//2)]=False
        i=j
      else:i+=1
    cum=np.concatenate([[0],np.cumsum(keep)])/100
    f=lambda t:float(cum[min(n,max(0,int(t*100)))])
    seg=[]
    # corte com fade curto
    d=np.diff(np.concatenate([[0],keep.astype(int),[0]]));ss=np.where(d==1)[0];ee=np.where(d==-1)[0]
    for s,t in zip(ss,ee):
      y=x[s*h:t*h].copy();k=min(120,len(y)//2);r=np.linspace(0,1,k);y[:k]*=r;y[-k:]*=r[::-1];seg.append(y)
    y=np.concatenate(seg)
    w='';depth=0;st=en=0
    for c,s,t in zip(a['characters']+[' '],a['character_start_times_seconds']+[0],a['character_end_times_seconds']+[0]):
      if c=='[':depth=1
      if depth:
        if c==']':depth=0
        continue
      if c.isspace():
        if w: words.append([w,T+f(st),T+f(en),b])
        w=''
      else:
        if not w: st=s
        w+=c;en=t
    out.append(y);T+=len(y)/SR
    g=np.zeros(int(SR*.1));out.append(g);T+=.1
  return np.concatenate(out),words,T
for m in('eleven_v3','eleven_multilingual_v2'):
  y,w,T=proc(m,.11);print(m,round(T,2),'fator',round(T/68.6,3))
m=sys.argv[1];y,w,T=proc(m,.11);k=T/68.6
(y*32767).clip(-32768,32767).astype(np.int16).tofile('v.raw')
subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','1','-i','v.raw','-af',f'atempo={k},loudnorm=I=-15:TP=-1.5','-ar','44100','voz.wav'])
w=[[a,round(s/k,3),round(e/k,3),b] for a,s,e,b in w];json.dump(w,open('words.json','w'),ensure_ascii=False)
print(len(w));print(' '.join(f'{a}@{s}' for a,s,e,b in w))
