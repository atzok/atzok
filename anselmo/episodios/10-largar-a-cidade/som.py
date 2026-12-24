import json,os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from mixar import mixar
t=json.load(open(P+'/tempos.json'))
ev=[('whoosh',c-.12,.3) for c in t['cortes'][1:]]+[('pop',t[k]-.1,.5) for k in ('larg','agua','net','posto','hor','fru','ch2','alag','bom','trat','cmt')]
ev+=[('chuva',t['chuva'],.3),('chuva',t['jan'],.35),('trovao',t['jan'],.45),('caixa',t['res']+.4,.45),('splash',t['ag2']-.1,.5),('pop',t['dem']+.75,.5),('pop',t['dem']+1.4,.5),('galinha',t['gal']+.4,.6),('impacto',t['fecha']+.35,.6),('cabra',t['cab']+.1,.6),('chuva',t['atol'],.3),('passaros',t['dia'],.9),('passaros',t['dia']+5.5,.5)]
mixar(P,t['total'],ev,.27)
