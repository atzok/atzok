import os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from doisfinais import dois
def ev(g,t):
  t['zero']=0
  return [g('grilos','zero',.4),g('chiado','zero',.35,1.2),g('grilos','sol',.35),g('fogo','ela',.35,.1),g('impacto','mesma',.45),g('fogo','dia',.25,.5),g('splash','ovo',.35,.45),g('chiado','frita',.6,-.3),g('chiado','frita',.5,.9),g('grilos','dev',.35),g('fogo','jan',.3),
  g('passaros','mato',.5),g('passaros','sua',.4),g('gota','sua',.6,.8),g('gota','sua',.6,1.7),g('gota','refr',.6),g('vento','ar',.4),g('impacto','arr',.55,.35)]+[g('pop','est',.5,.25+i*.14) for i in range(5)]+[g('impacto','pred',.32,.15+i*.35) for i in range(5)]+[g('vento','vento',.6),g('impacto','passa',.4),
  g('pop','todo',.4,.3),g('pop','todo',.4,.7),g('pop','todo',.4,1.1),g('pop','todo',.4,1.5),g('vento','qua',.4),g('fogo','cospe',.45),g('fogo','viz',.35),g('pop','dele',.55,.15),g('pop','bq',.5,.4),g('pop','men',.5,.15),g('pop','men',.5,.5),g('fogo','din',.25),
  g('pop','cons',.45,.3)]+[g('pop','tun',.4,.15+i*.2) for i in range(7)]+[g('passaros','tunel',.45),g('magica','telh',.4,.5),g('pop','laje',.5,.1),g('pop','laje',.5,.35),g('pop','praca',.5,.2),g('pop','praca',.5,.5),g('passaros','som',.45),g('impacto','obra',.45,.4),g('pop','cmt',.5,.1)]
dois(P,ev)
