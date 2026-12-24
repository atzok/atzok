# Duas trilhas: Instagram (até insc) e YouTube (até seg, pula para insc).
import json,os,sys,subprocess;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from mixar import mixar
t=json.load(open(P+'/tempos.json'));F=.95;seg=t['seg'];ins=t['insc'];cor=ins-F  # cor = ponto da fala original onde começa a parte do YouTube
def corta(f,saida): subprocess.run(['ffmpeg','-v','error','-y','-i',P+'/fala.mp3','-filter_complex',f,'-map','[o]',P+saida],check=True)
corta(f'[0]atrim=0:{cor},afade=out:st={cor-.03}:d=0.03[o]','/fala-ig.wav')
corta(f'[0]asplit[a][b];[a]atrim=0:{seg},afade=out:st={seg-.03}:d=0.03[c];[b]atrim={cor},asetpts=PTS-STARTPTS,afade=in:d=0.03[d];[c][d]concat=n=2:v=0:a=1[o]','/fala-yt.wav')
g=lambda s,k,v,d=0:(s,t[k]+d,v)
ev=[('whoosh',c-.12,.26) for c in t['cortes'][1:]]
ev+=[g('pop',k,.45,.1) for k in ('larg','seis','seca','net','posto','res','leva','ag2','hor','pl','dem','meia','bom','cmt')]
ev+=[g('galinha','bon',.35,.2),g('cabra','bon',.3,.6),g('whoosh','susto',.5,.2),g('chuva','chuva',.4),g('trovao','jan',.45),g('chuva','jan',.35),g('splash','sabao',.45),g('gota','agua',.8,.5),g('gota','agua',.7,1.1),g('caixa','res',.45,.4),g('galinha','leva',.4,.8),g('whoosh','nos',.4,.5),g('splash','ag2',.45),g('impacto','tel',.45,.05),g('whoosh','tel',.5,.15),g('splash','hor',.3,.9),g('splash','pl',.3,.7),g('pop','dem',.5,.5),g('pop','dem',.5,.95),g('galinha','gal',.6,.2),g('galinha','meia',.45,.6),g('impacto','fecha',.55,.85),g('alerta','rap',.3,.3),g('cabra','cab',.6,.3),g('chuva','sabe',.35),g('splash','alag',.5),g('splash','bom',.4,.3),g('impacto','trat',.35),g('chuva','atol',.3),g('splash','atol',.4,.3),g('passaros','dia',.8),g('passaros','fin',.45)]
base=[e for e in ev if e[1]<seg-.05]
ig=base+[('whoosh',seg-.12,.26),g('pop','seg',.55),g('pop','seg',.7,.75),g('pop','salva',.7),g('pop','manda',.7),g('galinha','manda',.3,.9)]
d=ins-seg;yt=base+[(s,x-d,v) for s,x,v in [('whoosh',ins-.12,.26),g('pop','insc',.55),g('pop','insc',.7,.75),g('caixa','sino',.55),g('galinha','forno',.3,.5)]]
mixar(P,ins,ig,.27,'/fala-ig.wav','/trilha-ig.wav');mixar(P,t['total']-d,yt,.27,'/fala-yt.wav','/trilha-yt.wav')
