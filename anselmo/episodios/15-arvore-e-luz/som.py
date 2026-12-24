import os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from doisfinais import dois
def ev(g,t):
  t['zero']=0
  return [g('chuva','zero',.35),g('vento','zero',.6),g('trovao','zero',.5,.9),g('estalo','cai0',.7,.05),g('impacto','cai0',.7,.72),g('faisca','luz0',.6),g('pop','povo',.5,.2),g('impacto','nada',.4,.1),g('whoosh','vem',.35),
  g('whoosh','pe',.3),g('pop','chao',.5,.15),g('magica','chao',.4,.5),g('pop','bur',.5,1.2),g('caixa','raiz',.45,.1),g('pop','raiz',.4,1.5),
  g('soca','cano',.5,.25),g('soca','cano',.5,.7),g('estalo','corta1',.65),g('soca','calc',.5,.25),g('soca','calc',.5,.75),g('estalo','corta2',.65),
  g('whoosh','mesa',.25,.3),g('whoosh','mesa',.25,.65),g('estalo','cede',.7),g('impacto','cede',.55,.25),g('passaros','cima',.35),g('faisca','choque',.6),g('estalo','podou',.6,.05),g('whoosh','podou',.4,.3),g('pop','torta',.5,.6),
  g('pop','cupim',.45,.1),g('pop','cupim',.45,.45),g('pop','cupim',.45,.8),g('soca','fora',.45,.3),g('soca','fora',.45,.6),g('estalo','dentro',.6,.3),g('impacto','oca',.5),
  g('chuva','vento',.35),g('vento','vento',.65),g('estalo','cai',.75,.1),g('impacto','cai',.7,.85),g('faisca','poste',.65,.1),g('impacto','poste',.6,.6),g('grilos','janta',.4),
  g('magica','cons',.5,.3),g('pop','cant',.5,.15),g('passaros','cant',.35),g('pop','certa',.45,.1),g('pop','certa',.45,.4),g('pop','certa',.45,.7),g('pop','pod2',.45,.15),g('soca','med',.4,.5),g('soca','med',.4,.75),g('whoosh','deb',.45),g('magica','deb',.45,.4),
  g('impacto','nao',.35,.1),g('impacto','derr',.55,.5),g('passaros','cmt',.4),g('pop','cmt',.5,.1)]
dois(P,ev)
