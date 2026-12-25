import os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from doisfinais import dois
def ev(g,t):
  t['zero']=0
  v=lambda s,k,n,vol,a=0,d=.2:[g(s,k,vol,a+i*d) for i in range(n)]
  return [g('passaros','zero',.45,0), g('grilos','zero',.25,0), g('soca','zero',.35,.3), g('magica','ini',.35,1.8), *v('pop','lix',9,.45,.3,.1),
  g('impacto','lix',.35,.9), g('passaros','deb',.5,0), g('whoosh','deb',.4,0), g('impacto','pob',.4,.9), g('trovao','lav',.3,.1),
  g('chuva','lav',.5,0), g('whoosh','lav',.4,1.2), *v('gota','lav',4,.4,.5,.4), g('magica','pre',.5,1.3), *v('pop','pre',4,.35,.3,.15),
  *v('estalo','cac',5,.5,1.7,.09), g('whoosh','ald',.45,0), g('fogo','ald',.4,0), g('magica','ald',.35,.4), *v('soca','jun',5,.35,.4,.5),
  *v('soca','res',3,.45,.3,.1), *v('soca','res',3,.45,.8,.1), *v('estalo','res',3,.35,2.0,.1), g('fogo','fog',.6,0), *v('estalo','fog',3,.4,.4,.35),
  *v('soca','ano',4,.5,.1,.22), g('pop','sgd',.5,.6), g('magica','sgd',.35,.8), *v('gota','fur',4,.4,.2,.35), *v('pop','fur',10,.42,1.3,.09),
  g('impacto','doi',.4,1.1), g('magica','doi',.35,1.3), g('pop','man',.4,.1), g('whoosh','man',.4,1.0), g('soca','man',.5,1.5),
  g('alerta','ven',.35,.8), g('impacto','ven',.4,.95), g('magica','ven',.45,2.2), *v('estalo','dsc',5,.5,.1,.18), *v('soca','ral',4,.35,.1,.16),
  g('bolhas','tpt',.35,.2), *v('estalo','tpt',3,.4,.1,.3), g('fogo','tor',.5,0), g('pop','far',.5,.1), g('magica','far',.4,.3),
  g('impacto','cie',.35,.1), g('passaros','cas',.5,0), *v('soca','cas',4,.4,3.4,.12), g('pop','cau',.45,.1), g('magica','gen',.4,.6),
  g('passaros','par',.5,0), g('pop','avo',.45,1.0), *v('estalo','avo',3,.35,.3,.7), *v('soca','faz',5,.55,.15,.7), *v('soca','cur',6,.4,.3,.1),
  *v('soca','mis',4,.35,.3,.1), *v('pop','mis',5,.4,.7,.08), g('magica','mis',.35,.9), g('impacto','iro',.35,2.7), g('pop','cmt',.5,.1),
  g('passaros','cmt',.3,0)]
dois(P,ev)
