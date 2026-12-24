import json,subprocess,base64,sys,concurrent.futures as cf
B=["Quem pendurou um galão de descarga na parede? Parabéns ao projetista!",
"Um e trinta por dois e oitenta: corredor com chuveiro.",
"Lâmpada no fio, clima de interrogatório. Azulejo que já nasceu sujo. Espelho maior? Agora é o dobro de mancha.",
"Banheira? Só se a porta virar enfeite. Limpa tudo, rapaziada!",
"Primeiro, o cano some na parede. No chão, piso brilhante vira pista de patinação. Vai de terracota antiderrapante. Mais mármore falso? Chega de mapa-múndi! Azulejo branco, rejunte terracota. E a descarga, finalmente, desceu do palco.",
"Agora segura: faixa azul-cobalto, gabinete com palhinha e cuba mostarda, parecendo travessa de domingo. Espelheira esconde, prateleira mostra, e ninguém mais derruba doze potes.",
"A cortina âmbar transforma banho de terça em pôr do sol. No ralo, um cestinho segura o cabelo. Levanta, bate no lixo, acabou.",
"A lâmpada ganhou globo, o espelho ganhou arandela, e já tem samambaia querendo pagar aluguel.",
"Ficou bonito ou ficou metido? Comenta, salva pra sua reforma e me responde uma coisa:"]
def g(a):
  m,i=a; t=("[sarcastic] " if m=='eleven_v3' else "")+B[i]
  body={"text":t,"model_id":m,"voice_settings":{"stability":0.5 if m=='eleven_v3' else .4,"similarity_boost":.8,"style":.5}}
  r=subprocess.run(['curl','-s','-m','90','-X','POST','https://api.elevenlabs.io/v1/text-to-speech/uryfaA1hk373NdUgXjsg/with-timestamps?output_format=mp3_44100_128','-H','xi-api-key: x','-H','Content-Type: application/json','--data-binary','@-'],input=json.dumps(body).encode(),capture_output=True).stdout
  d=json.loads(r)
  if 'audio_base64' not in d: return m,i,str(d)[:200]
  p=f'aud/{m}_{i}'; open(p+'.mp3','wb').write(base64.b64decode(d['audio_base64'])); json.dump(d['alignment'],open(p+'.json','w'))
  return m,i,round(d['alignment']['character_end_times_seconds'][-1],2)
with cf.ThreadPoolExecutor(4) as e:
  for r in e.map(g,[(m,i) for m in ('eleven_v3',) for i in range(9)]): print(*r)
