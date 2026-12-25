import os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from doisfinais import dois
def ev(g,t):
  t['zero']=0
  return [g('motor','zero',.25),g('impacto','zero',.4,1.6),g('whoosh','vid',.35),g('motor','ar',.45),g('chiado','ar',.3),g('impacto','base',.4,.15),g('magica','boa',.55,.1),g('passaros','boa',.4),g('pop','bora',.45,.3),
  g('whoosh','vira',.55,.4),g('pop','norte',.5,.15),g('whoosh','ver',.35,.2),g('impacto','ver',.35,1.2),g('pop','ver',.4,1.6),g('whoosh','inv',.35,.2),g('magica','entra',.45),g('magica','graca',.4,.2),g('passaros','qua',.45),g('pop','qua',.4,.15),g('whoosh','poe',.3),g('pop','poe',.4,.15),g('impacto','pedra',.5,.2),g('soca','tran',.5,.3),
  g('whoosh','pat',.35),g('gota','pat',.5,.6),g('gota','pat',.5,1.2),g('vento','ven',.55)]+[g('pop','pla',.45,.2+i*.16) for i in range(4)]+[g('chuva','cis',.25),g('gota','cis',.5,.4),g('gota','cis',.5,.9),
  g('pop','pis',.4,.1),g('splash','pode',.5,.2),g('pop','lad',.45,.7),g('bolhas','bom',.45),g('magica','bom',.4,2.9),g('apito' if False else 'pop','gra',.45,.2)]+[g('pop','tro',.42,.15+i*.14) for i in range(7)]+[g('magica','jab',.5,.5),
  g('passaros','lux',.35),g('impacto','con',.3,.4),g('passaros','fav',.45),g('pop','cmt',.5,.1)]
dois(P,ev)
