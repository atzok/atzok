import json,os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from mixar import mixar
t=json.load(open(P+'/tempos.json'))
ev=[('whoosh',c-.12,.3) for c in t['cortes'][1:]]+[('pop',t[k]-.1,.5) for k in ('plano','alto','rio','lona','menor','capa','vao','canal','saida','iso','saco','manta','cmt')]
ev+=[('chuva',0,.4),('chuva',t['pe'],.3),('chuva',t['sobra'],.35),('chuva',t['mundo'],.4),('chuva',t['pronto'],.3),('trovao',1.0,.6),('trovao',t['mundo']+.4,.6),('impacto',t['galho'],.9),('gota',t['enc']+.2,2.5),('alerta',t['bacia'],.3),('alerta',t['nunca']-.05,.45),('impacto',t['nunca'],.6)]
mixar(P,t['total'],ev,.24)
