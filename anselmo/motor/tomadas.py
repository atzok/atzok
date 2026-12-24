# python3 motor/tomadas.py <episodio> [n]: grava n tomadas da fala, mede ritmo e variação de tom, confere por transcrição.
# Compara com a fala do vídeo 2 e deixa tudo em <episodio>/tomadas. Escolher: python3 motor/tomadas.py <episodio> usa <k>
import json,sys,base64,subprocess,os,shutil,difflib,re
from concurrent.futures import ThreadPoolExecutor
import numpy as np
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','episodios');P=os.path.join(R,sys.argv[1]);D=P+'/tomadas'
if len(sys.argv)>3 and sys.argv[2]=='usa':
  shutil.copy(f'{D}/{sys.argv[3]}.mp3',P+'/fala.mp3');shutil.copy(f'{D}/{sys.argv[3]}.json',P+'/palavras.json');sys.exit()
os.makedirs(D,exist_ok=True);txt=open(P+'/roteiro.txt').read().strip()
def tom(f):
  x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float);o=[];e=[]
  for i in range(0,len(x)-400,160):
    s=x[i:i+400]-x[i:i+400].mean();r=(s*s).mean()**.5
    if r<400: continue
    c=np.correlate(s,s,'full')[399:];k=27+int(np.argmax(c[27:115]))
    if c[k]>.5*c[0]: o.append(8000/k);e.append(20*np.log10(r))
  p=np.percentile(o,[10,50,90]);return 'tom %.0f Hz, variação %.1f semitons, volume ±%.1f dB'%(p[1],12*np.log2(p[2]/p[0]),np.std(e))
lim=lambda s:re.sub(r'[^\w\s]','',s.lower()).split()
def grava(k):
  b={'text':txt,'model_id':'eleven_v3','voice_settings':{'stability':0.5}}
  d=json.loads(subprocess.run(['curl','-s','-m','115','-X','POST','https://api.elevenlabs.io/v1/text-to-speech/uryfaA1hk373NdUgXjsg/with-timestamps?output_format=mp3_44100_192','-H','Content-Type: application/json','--data-binary','@-'],input=json.dumps(b).encode(),capture_output=True).stdout)
  if 'audio_base64' not in d: return f'{k}: {str(d)[:300]}'
  f=f'{D}/{k}.mp3';open(f,'wb').write(base64.b64decode(d['audio_base64']));a=d['alignment'];w=[];c=None
  for ch,s,e in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
    if ch.isspace(): c=None;continue
    if c is None: c={'t':'','s':round(s,3),'e':e};w.append(c)
    c['t']+=ch;c['e']=round(e,3)
  json.dump(w,open(f'{D}/{k}.json','w'),ensure_ascii=False)
  t=json.loads(subprocess.run(['curl','-s','-m','100','https://api.elevenlabs.io/v1/speech-to-text','-F','model_id=scribe_v1','-F','language_code=por','-F',f'file=@{f}'],capture_output=True).stdout).get('text','')
  A,B=lim(txt),lim(t);m=difflib.SequenceMatcher(None,A,B);df=[(' '.join(A[i:j]),' '.join(B[x:y])) for o,i,j,x,y in m.get_opcodes() if o!='equal']
  return f'{k}: {w[-1]["e"]:.1f}s {len(w)/w[-1]["e"]:.2f} pal/s | {tom(f)} | diferenças {df}'
for r in ('01-quintal','02-quintal-maximo'): print(r,tom(f'{R}/{r}/fala.mp3'))
with ThreadPoolExecutor(4) as x:
  for r in x.map(grava,range(1,int(sys.argv[2] if len(sys.argv)>2 else 4)+1)): print(r)
