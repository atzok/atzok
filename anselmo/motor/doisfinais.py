# dois(P, ev, folga): monta trilha-ig.wav e trilha-yt.wav. ev(g,t) devolve os sons; g(som, chave de t, volume, atraso).
import json,subprocess
from mixar import mixar
def dois(P,ev,F=.95,musica=.27):
  t=json.load(open(P+'/tempos.json'));seg,ins=t['seg'],t['insc'];cor=ins-F;d=ins-seg
  def corta(f,s): subprocess.run(['ffmpeg','-v','error','-y','-i',P+'/fala.mp3','-filter_complex',f,'-map','[o]',P+s],check=True)
  corta(f'[0]atrim=0:{cor},afade=out:st={cor-.03}:d=0.03[o]','/fala-ig.wav')
  corta(f'[0]asplit[a][b];[a]atrim=0:{seg},afade=out:st={seg-.03}:d=0.03[c];[b]atrim={cor},asetpts=PTS-STARTPTS,afade=in:d=0.03[d];[c][d]concat=n=2:v=0:a=1[o]','/fala-yt.wav')
  g=lambda s,k,v,x=0:(s,max(0,t[k]+x),v)
  b=[('whoosh',c-.12,.26) for c in t['cortes'][1:] if c<seg-.05]+ev(g,t)
  ig=b+[('whoosh',seg-.12,.26),g('pop','seg',.55),g('pop','seg',.7,.75),g('pop','salva',.7),g('pop','manda',.7)]
  yt=b+[(s,x-d,v) for s,x,v in [('whoosh',ins-.12,.26),g('pop','insc',.55),g('pop','insc',.7,.75),g('caixa','sino',.55)]]
  mixar(P,ins,ig,musica,'/fala-ig.wav','/trilha-ig.wav');mixar(P,t['total']-d,yt,musica,'/fala-yt.wav','/trilha-yt.wav')
