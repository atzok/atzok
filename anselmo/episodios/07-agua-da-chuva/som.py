import json,os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from mixar import mixar
t=json.load(open(P+'/tempos.json'))
ev=[('whoosh',c-.12,.3) for c in t['cortes'][1:]]+[('pop',t[k]-.1,.5) for k in ('din','cem','dez','calha','cano','coco','bol','tela','fech','desc','cmt')]
ev+=[('chuva',0,.35),('chuva',t['bora'],.3),('chuva',t['bora']+6,.25),('chuva',t['choveu'],.35),('chuva',t['pode'],.3),('caixa',t['mil'],.5),('impacto',t['tampa1'],.6),('gota',t['enche']+.3,2.5),('gota',t['segue'],2.5),('alerta',t['mosq'],.25),('splash',t['desc'],.6),('alerta',t['bebe'],.35)]
mixar(P,t['total'],ev,.27)
