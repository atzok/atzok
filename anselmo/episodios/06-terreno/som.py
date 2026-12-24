import json,os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from mixar import mixar
t=json.load(open(P+'/tempos.json'))
ev=[('whoosh',c-.12,.3) for c in t['cortes'][1:]]+[('pop',t[k]-.1,.5) for k in ('para','meio','quartos','var','arv','sombra','placa','calha','caixa','ent','ban','cacho','curva','cmt')]
ev+=[('impacto',t['pil']-.3,.6),('impacto',t['desc'],.9),('trovao',t['barr'],.45),('chuva',t['baixo'],.3),('chuva',t['agua'],.3),('chuva',t['cada'],.3),('splash',t['alaga'],.5),('whoosh',t['leva'],.8),('alerta',t['nunca'],.25),('gota',t['guarda']+.3,2.5),('impacto',t['pe'],.6)]
mixar(P,t['total'],ev)
