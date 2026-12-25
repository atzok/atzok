import os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from doisfinais import dois
def ev(g,t):
  t['zero']=0
  return [g('impacto','zero',.4,1.1),g('passaros','zero',.3),g('vento','pal',.6),g('pop','pal',.4,.1),g('vento','mal',.7),g('estalo','mal',.5,.6),g('impacto','mal',.5,1.3),g('pop','vem',.35,.1),
  g('pop','p1',.5,.1),g('soca','far',.4,.3),g('pop','far',.45,1.6)]+[g('soca','emp',.4,.15+i*.28) for i in range(5)]+[g('whoosh','reb',.4,.2),g('soca','reb',.35,.7),g('chiado','cal',.35),g('pop','cal',.4,.1),g('vento','fri',.4),g('pop','fri',.4,.1),g('impacto','fol',.4,.7),
  g('pop','p2',.5,.1),g('magica','cre',.55),g('whoosh','cre',.35,.2),g('motor','pes',.35),g('impacto','pes',.45,.2),g('chiado','cor',.45,.1),g('chiado','cor',.4,.8),g('pop','cor',.45,1.4),g('splash','tra',.55,.6),g('estalo','ver',.45,.8),g('estalo','far2',.55,.4),g('impacto','far2',.5,.9),
  g('pop','p3',.5,.1),g('soca','mis',.45,.1),g('soca','mis',.45,.6),g('soca','mis',.45,1.1),g('impacto','bot',.4,.3),g('soca','bot',.4,.7),g('magica','sec',.35,.2),g('magica','ado',.5,.2),g('passaros','min',.4),
  g('whoosh','tel',.35,.3),g('pop','tel',.45,.6),g('pop','cam',.45,.3),g('soca','cam',.45,1.8),g('pop','cam',.45,3.1),g('magica','cam',.4,3.5),g('passaros','emb',.4),g('impacto','pesa',.5,.3),g('soca','est',.4,.2),
  g('impacto','sab',.35,1.1),g('impacto','nlo',.35,.4),g('trovao','agu',.6),g('chuva','agu',.4),g('pop','tre',.35,.2),g('chuva','pe',.35),g('impacto','pe',.55,.25),g('chuva','cha',.3),g('impacto','cha',.55,.3),
  g('impacto','sus',.4,.3),g('pop','arq',.45,.1),g('vento','lob',.55,.5),g('vento','lob',.55,1.1),g('impacto','can',.35,.2),g('soca','ped',.55,.1),g('soca','ped',.55,.35),g('soca','ped',.55,.6),g('magica','boa',.4),g('pop','vis',.45,.1),g('pop','cmt',.5,.1)]
dois(P,ev)
