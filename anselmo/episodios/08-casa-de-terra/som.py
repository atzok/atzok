import json,os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from mixar import mixar
t=json.load(open(P+'/tempos.json'))
ev=[('whoosh',c-.12,.3) for c in t['cortes'][1:]]+[('pop',t[k]-.1,.5) for k in ('barro','terra','areia','arg','arame','pedra','cal2','cmt')]
ev+=[('soca',t[k],1.3) for k in ('s1','s2','s3')]+[('chuva',t['agua']-.2,.35),('trovao',t['agua']-.3,.5),('impacto',t['bota'],.8),('impacto',t['chap'],.7),('chuva',t['chuva']-.2,.3),('impacto',t['cai'],.8),('caixa',t['ent'],.5),('impacto',t['noite'],.5)]
mixar(P,t['total'],ev)
