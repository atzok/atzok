# mixar(pasta, eventos): voz na frente, música abaixa com a voz, efeitos [(som, tempo, ganho)].
import subprocess,os
def mixar(P,D,ev,musica=.30,fala='/fala.mp3',saida='/trilha.wav'):
 S=os.path.join(P,'../../som/');a=['ffmpeg','-v','error','-y','-i',P+fala,'-i',S+'musica.mp3'];n=[]
 f=[f'[0]loudnorm=I=-15:TP=-1.5:LRA=7,aresample=44100,aformat=channel_layouts=stereo,apad=whole_dur={D},asplit=2[v][k]',f'[1]aresample=44100,volume={musica},atrim=0:{D},afade=out:st={D-1.2}:d=1.2[m0]','[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=350[m]']
 for i,(e,x,g) in enumerate(ev):
  a+=['-i',S+e+'.mp3'];f.append(f'[{i+2}]aresample=44100,aformat=channel_layouts=stereo,volume={g},adelay={max(0,int(x*1000))}:all=1[e{i}]');n.append(f'[e{i}]')
 f.append('[v][m]'+''.join(n)+f'amix=inputs={len(n)+2}:normalize=0,alimiter=limit=0.84:level=0,atrim=0:{D}[o]')
 subprocess.run(a+['-filter_complex',';'.join(f),'-map','[o]',P+saida],check=True)
