import json,os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from mixar import mixar
t=json.load(open(P+'/tempos.json'))
ev=[('whoosh',c-.12,.3) for c in t['cortes'][1:]]+[('pop',t[k]-.1,.5) for k in ('da','quatro','parede','pend','alf','ceb','man','balde','tres','minh','casca','abe','areia','viz','dec','pred','mato','cmt')]
ev+=[('gota',t['pinga'],2.5),('gota',t['cospe'],2.5),('gota',t['adu'],2.5),('abelha',t['jat'],1.0),('alerta',t['mosq'],.25),('impacto',t['pred'],.7)]
mixar(P,t['total'],ev)
