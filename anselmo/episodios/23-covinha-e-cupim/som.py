import os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from doisfinais import dois
def ev(g,t):
  t['zero']=0
  v=lambda s,k,n,vol,a=0,d=.2:[g(s,k,vol,a+i*d) for i in range(n)]
  return [g('vento','zero',.3,0), *v('soca','zero',3,.55,.7,.28), g('magica','cup',.35,.6), g('pop','cup',.5,2.3), g('impacto','cup',.35,1.6),
  g('whoosh','bur',.4,0), g('vento','bur',.35,0), g('trovao','chu',.3,.9), g('chuva','chu',.5,1.2), *v('splash','chu',3,.3,2.0,.5),
  g('pop','zai',.4,.1), g('magica','zai',.45,2.7), *v('soca','cav',4,.55,.5,.95), *v('pop','pal',9,.4,.1,.11), *v('soca','est',6,.4,.5,.1),
  g('magica','fun',.5,.3), *v('pop','fun',5,.45,.5,.09), *v('estalo','com',9,.4,.3,.3), g('chuva','agu',.5,0), *v('gota','agu',3,.45,.6,.4),
  g('bolhas','agu',.4,2.4), g('magica','spo',.45,.4), g('bolhas','spo',.3,.3), *v('pop','sem',6,.4,.1,.09), g('whoosh','sem',.4,.8),
  g('magica','sem',.4,1.2), g('pop','sor',.4,.1), g('impacto','sor',.35,2.5), g('trovao','ped',.3,.1), g('chuva','ped',.45,0),
  g('splash','ped',.35,.9), *v('soca','ped',3,.45,1.9,.1), g('vento','esq',.6,0), g('impacto','esq',.35,1.1), g('pop','yac',.4,.1),
  g('magica','yac',.4,2.5), *v('soca','mai',2,.55,.3,.95), g('pop','mai',.45,.9), g('alerta','doi',.28,.9), g('pop','doi',.35,1.0),
  g('whoosh','flo',.5,.3), *v('pop','flo',14,.38,.4,.11), g('passaros','flo',.6,.8), g('magica','flo',.4,2.0), g('soca','qui',.4,.3),
  *v('pop','fai',5,.4,.1,.1), *v('soca','fai',4,.35,.9,.09), *v('estalo','fai',4,.35,1.4,.09), g('chuva','fai',.5,2.4), g('estalo','iro',.35,.5),
  g('impacto','iro',.35,2.3), g('pop','cmt',.5,.1), g('passaros','cmt',.3,0)]
dois(P,ev)
