import json,os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from mixar import mixar
t=json.load(open(P+'/tempos.json'))
ev=[('whoosh',c-.12,.3) for c in t['cortes'][1:]]+[('pop',t[k]-.1,.5) for k in ('leite0','queijo0','mel0','ovo0','ban0','dban','dmil','dcan','caldo','queijo','mant','carr','est','casca','sab','s1','s2','s3','cmt')]
ev+=[('impacto',t['max'],.7),('splash',t['tanque']+1.0,.9),('gota',t['suja']+.4,2.5),('cabra',t['cabras']-.1,.45),('cabra',t['s2']+.6,.3),('galinha',t['gal']-.2,.5),('galinha',t['ovo'],.5),('abelha',t['abe']-.1,1.1),('abelha',t['polen']+1.6,.6),('alerta',t['ven']-.05,.45),('cabra',t['ven']+.35,.5),('impacto',t['cerca'],.6)]
mixar(P,t['total'],ev)
