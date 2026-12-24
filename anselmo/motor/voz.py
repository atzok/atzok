# python3 motor/voz.py <episodio> [voice_id]: grava roteiro.txt e tira o tempo de cada palavra. Sem acelerar nem cortar pausas.
import json,sys,base64,subprocess,os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','episodios',sys.argv[1]);V=sys.argv[2] if len(sys.argv)>2 else 'uryfaA1hk373NdUgXjsg'
b={'text':open(P+'/roteiro.txt').read().strip(),'model_id':'eleven_v3','voice_settings':{'stability':0.5}}
r=subprocess.run(['curl','-s','-m','115','-X','POST',f'https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=mp3_44100_192','-H','Content-Type: application/json','--data-binary','@-'],input=json.dumps(b).encode(),capture_output=True).stdout
d=json.loads(r)
if 'audio_base64' not in d: sys.exit(str(d)[:400])
open(P+'/fala.mp3','wb').write(base64.b64decode(d['audio_base64']));a=d['alignment'];w=[];c=None
for ch,s,e in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
  if ch.isspace(): c=None;continue
  if c is None: c={'t':'','s':round(s,3),'e':e};w.append(c)
  c['t']+=ch;c['e']=round(e,3)
json.dump(w,open(P+'/palavras.json','w'),ensure_ascii=False);print(len(w),'palavras',w[-1]['e'],'s')
