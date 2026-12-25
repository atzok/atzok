import os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from doisfinais import dois
def ev(g,t):
  t['zero']=0
  return [g('impacto','zero',.4,.3),g('galinha','zero',.35,.5),g('pop','hor',.4,.25),g('galinha','hor',.5,1.3),g('pop','hor',.4,1.4),g('whoosh','and',.35)]+[g('soca','and',.25,.15+i*.26) for i in range(7)]+[g('magica','sgr',.55,.2)]+[g('pop','sgr',.42,.4+i*.28) for i in range(4)]+[g('pop','usa',.45,.1),g('whoosh','lon',.35),
  g('whoosh','r1',.45),g('pop','r1',.5,.08),g('pop','tem',.4,.1),g('impacto','esq',.35,.4),g('fogo','esq',.25),g('soca','tres',.3,.1),g('soca','tres',.3,.45),g('soca','tres',.3,.8),g('magica','tres',.4,.9),
  g('whoosh','r2',.45),g('pop','r2',.5,.08),g('galinha','gal',.55),g('pop','com',.45,.1),g('soca','vai',.25,.1),g('soca','vai',.25,.5),g('soca','cas',.45,.6),g('pop','vol',.45,.3),g('galinha','vol',.4,.6),
  g('whoosh','r3',.45),g('pop','r3',.5,.08),g('pop','roc',.4,.1),g('soca','plan',.5,.1),g('soca','plan',.5,.75),g('soca','plan',.5,1.4),g('passaros','qui',.45),
  g('whoosh','r4',.45),g('pop','r4',.5,.08),g('cabra','pas',.5,.2),g('vento','som',.35),g('soca','len',.5,.2),
  g('whoosh','r5',.45),g('pop','r5',.5,.08),g('passaros','mat',.55),g('impacto','nada',.45,.6),g('gota','nas',.5,.1),g('gota','nas',.5,.7),g('passaros','nas',.4,.9),g('abelha','abe',.45),
  g('pop','cx',.45,.1),g('splash','des',.45,.2),g('chuva','des',.25,.2)]+[g('pop','din',.45,1.0+i*.45) for i in range(3)]+[g('caixa','ces',.5,.35),g('caixa','pag',.5,.9),g('impacto','cal',.35,.2)]+[g('pop','cad',.45,.1+i*.4) for i in range(4)]+[g('passaros','bom',.35)]+[g('soca','per',.35,.1+i*.35) for i in range(4)]+[g('pop','cmt',.5,.1)]
dois(P,ev)
