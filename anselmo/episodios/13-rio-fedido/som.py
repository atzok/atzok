import os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from doisfinais import dois
def ev(g,t):
  t['zero']=0
  return [g('moscas','zero',.16,.2),g('pop','zero',.5,.65),g('bolhas','zero',.4,.3),g('moscas','pois',.12),g('passaros','peixe',.45),g('splash','peixe',.45,.5),g('splash','nadar',.5,.2),g('splash','nadar',.35,.9),g('passaros','barco',.4),g('splash','barco',.3,.4),
  g('impacto','matou',.45),g('bolhas','quem',.45),g('moscas','cheira',.14),g('splash','coco',.45,.2),g('bolhas','coco',.6,.4),g('pop','desc',.4),g('splash','desc',.6,.05),g('bolhas','cano',.5),g('splash','cano',.4,1.6)]+[g('pop','bac',.4,.7+i*.13) for i in range(6)]+[g('bolhas','bac',.5),g('bolhas','come',.5),g('pop','gasta',.5,.5),g('bolhas','mais',.5),g('impacto','resp',.45,-.35),
  g('bolhas','acaba',.55),g('bolhas','gas',.7),g('chiado','gas',.3,.6),g('impacto','fedor',.5,.1),g('moscas','fedor',.18),g('passaros','curva',.45),g('soca','reto',.5,.3),g('soca','reto',.5,.7),g('estalo','mata',.4),g('impacto','mata',.4,.9),g('motor','aven',.3),g('buzina','aven',.45,.6),
  g('chuva','lava',.4),g('trovao','lava',.35),g('chuva','oleo',.35),g('splash','oleo',.4,.4),g('splash','oleo',.4,1.3),g('pop','suf',.45,.4),g('impacto','para',.5,.4),g('bolhas','volta',.6),g('magica','volta',.6,.3),g('passaros','cheiro',.45),g('magica','cheiro',.6,.1),g('pop','planta',.5,.1),g('pop','planta',.5,.35),g('splash','px',.5,.1),g('passaros','garca',.5),g('splash','garca',.35,.6),
  g('pop','liga',.5,.2),g('bolhas','liga',.4,.4),g('bolhas','cobra',.35),g('pop','cobra',.5,.15),g('pop','beira',.5,.1),g('pop','beira',.5,.35),g('passaros','fede',.4),g('impacto','joga',.45,1.0),g('pop','cmt',.5,.1),g('passaros','cmt',.3)]
dois(P,ev)
