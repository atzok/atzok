# python3 motor/respira.py <ep> [alvo sílabas/s]: alarga as pausas de fim de frase até chegar no ritmo do padrão. Não mexe na voz. Mostra onde cortar os dois finais.
import json,re,subprocess,struct,sys
E=f'episodios/{sys.argv[1]}/';alvo=float(sys.argv[2]) if len(sys.argv)>2 else 5.0;w=json.load(open(E+'palavras.json'));R=44100
le=lambda f:struct.unpack('<%dh'%(len(f)//2),f);x=list(le(subprocess.run(['ffmpeg','-v','error','-i',E+'fala.mp3','-ac','1','-ar',str(R),'-f','s16le','-'],capture_output=True).stdout))
def quieto(s,de=.45,ate=.04):
  c=[s-de+j*.01 for j in range(int((de+ate)/.01))];return min(c,key=lambda a:sum(v*v for v in x[max(0,int((a-.03)*R)):int((a+.03)*R)]))
sil=sum(len(re.findall(r'[aeiouáéíóúâêôãõà]+',p['t'].lower())) for p in w);falta=sil/alvo-w[-1]['e'];pts=[i for i in range(1,len(w)) if re.search(r'[.!?]"?$',w[i-1]['t'])]
if falta>.3:
  g=min(.32,falta/len(pts));cor=[(i,quieto(w[i]['s'],max(.1,min(.45,w[i]['s']-w[i-1]['e']+.12)))) for i in pts];out=[];a=0
  for i,c in cor:
    k=int(c*R);f=int(.008*R);p=x[a:k]
    for j in range(min(f,len(p))):p[-1-j]=int(p[-1-j]*j/f)
    if a:
      for j in range(min(f,len(p))):p[j]=int(p[j]*j/f)
    out+=p+[0]*int(g*R);a=k
  p=x[a:]
  for j in range(f):p[j]=int(p[j]*j/f)
  out+=p
  for i,_ in cor:
    for q in w[i:]:q['s']=round(q['s']+g,3);q['e']=round(q['e']+g,3)
  x=out;subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(R),'-ac','1','-i','-','-b:a','192k',E+'fala.mp3'],input=struct.pack('<%dh'%len(x),*x),check=True);json.dump(w,open(E+'palavras.json','w'),ensure_ascii=False)
  print('pausa extra por frase %.2f s'%g)
print('sílabas/s %.2f, fim %.1f s'%(sil/w[-1]['e'],w[-1]['e']))
for n in('Segue','inscreve'):
  i=[k for k,p in enumerate(w) if p['t']==n][-1]-(n=='inscreve');print(n,w[i]['s'],'cortar em %.2f'%quieto(w[i]['s'],.5,.0))
