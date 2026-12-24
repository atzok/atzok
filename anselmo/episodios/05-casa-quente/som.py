import json,os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from mixar import mixar
t=json.load(open(P+'/tempos.json'))
ev=[('whoosh',c-.12,.3) for c in t['cortes'][1:]]+[('pop',t[k]-.1,.5) for k in ('laje','pinta','manta','vao','baixo','alto','toldo','trel','arv','manha','porta','cmt')]
ev+=[('impacto',t['forno'],.7),('alerta',t['tarde'],.3),('whoosh',t['vento']+.1,.5),('impacto',t['lig'],.5)]
mixar(P,t['total'],ev)
