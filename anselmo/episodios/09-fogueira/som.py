import json,os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from mixar import mixar
t=json.load(open(P+'/tempos.json'))
ev=[('whoosh',c-.12,.3) for c in t['cortes'][1:]]+[('pop',t[k]-.1,.5) for k in ('pro','cinco','terra','c1','c2','fg','out','pan','qt','cmt','c3','mi')]
ev+=[('fogo',0,.7),('alerta',t['mato']-.4,.35),('impacto',t['nao']+.1,.7),('soca',t['c1']+.3,.8),('soca',t['c2']+.2,.8),('pop',t['tatu'],.8),('fogo',t['fg']-.2,.6),('fogo',t['lenha'],.6),('fogo',t['bel'],.6),('fogo',t['soz'],.5),('splash',t['j1']+.1,.5),('chiado',t['j1']+.3,.8),('splash',t['j2']+.1,.5),('chiado',t['j2']+.3,.7),('alerta',t['qt'],.25),('passaros',t['fin'],.5)]
mixar(P,t['total'],ev,.27)
