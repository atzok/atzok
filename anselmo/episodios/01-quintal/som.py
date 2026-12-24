# Mixagem: voz na frente, música que abaixa com a voz, efeitos presos aos tempos da cena.
import json,subprocess,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));t=json.load(open('tempos.json'));S='../../som/';D=t['total']
P=json.load(open('palavras.json'));agua=next(p['s'] for p in P if p['t']=='água,')
ev=[('whoosh',c-.12,.32) for c in t['cortes'][1:] if c not in (t['tom'],t['ceb'],t['cou'])]
ev+=[('caixa',x,.35) for x in (agua,t['verd'],t['lixo'],t['ovo'])]+[('impacto',t['tamb']+.28,.9),('galinha',t['func']-.3,.5),('galinha',t['ovo']-.3,.6),('galinha',t['cmt']+1.2,.25),('gota',t['ping'],2.5)]
ev+=[('pop',x,.45) for x in (t['cinco'],t['oito'],t['agua'],t['com'],t['adu'],t['oitoc'],t['calha'],t['cano'],t['cis'],t['got'],t['ela']+.2,t['ela']+.35,t['ela']+.5,t['comp'],t['alf'],t['cou'],t['tom'],t['ceb'],t['ovf'],t['cmt'])]
ev+=[('chuva',t['chuva'],.35),('chuva',t['chuva']+7.3,.28)]
a=['ffmpeg','-v','error','-y','-i','fala.mp3','-i',S+'musica.mp3'];f=[f'[0]loudnorm=I=-15:TP=-1.5:LRA=7,aresample=44100,aformat=channel_layouts=stereo,apad=whole_dur={D},asplit=2[v][k]',
 f'[1]aresample=44100,volume=0.30,atrim=0:{D},afade=out:st={D-1.2}:d=1.2[m0]','[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=350[m]'];n=[]
for i,(e,x,g) in enumerate(ev):
  a+=['-i',S+e+'.mp3'];f.append(f'[{i+2}]aresample=44100,aformat=channel_layouts=stereo,volume={g},adelay={max(0,int(x*1000))}:all=1[e{i}]');n.append(f'[e{i}]')
f.append('[v][m]'+''.join(n)+f'amix=inputs={len(n)+2}:normalize=0,alimiter=limit=0.84:level=0,atrim=0:{D}[o]')
subprocess.run(a+['-filter_complex',';'.join(f),'-map','[o]','trilha.wav'],check=True)
