import os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from doisfinais import dois
def ev(g,t):
  t['zero']=0
  v=lambda s,k,n,vol,a=0,d=.2:[g(s,k,vol,a+i*d) for i in range(n)]
  return [g('passaros','zero',.35,0), g('gota','zero',.5,.3), g('splash','ini',.35,.9), g('whoosh','mil',.45,0),
  g('magica','mil',.35,.3), g('pop','chi',.4,.1), g('pop','chi',.5,1.5), g('passaros','mor',.35,0), g('whoosh','mor',.3,1.3),
  g('impacto','esc',.5,.2), *v('soca','esc',6,.45,.3,.11), *v('gota','esc',5,.4,1.1,.1), g('magica','esc',.4,.9), g('soca','bar',.4,.4),
  g('gota','bar',.45,3.0), g('bolhas','bar',.3,3.2), g('bolhas','enc',.3,.3), g('gota','enc',.5,1.0), g('gota','enc',.5,2.0),
  g('alerta','bom',.25,.3), g('impacto','bom',.4,1.2), g('whoosh','ond',.45,.1), g('passaros','cim',.5,0), g('chuva','beb',.5,0),
  *v('gota','beb',3,.45,1.6,.5), g('pop','cam',.45,1.3), g('pop','cam',.45,2.4), g('pop','cam',.45,3.6), g('magica','cui',.4,.1),
  *v('splash','mud',5,.25,.3,.55), g('estalo','doi',.5,.1), g('impacto','doi',.3,.2), g('gota','bon',.4,.3), g('splash','bon',.3,.9),
  *v('splash','sol',3,.4,.5,.22), *v('splash','sol',3,.35,1.3,.22), *v('pop','pei',3,.55,1.0,.22), *v('estalo','pei',3,.4,1.6,.12), g('pop','pat',.4,.1),
  g('alerta','pat',.3,1.9), *v('pop','adu',6,.35,.3,.16), g('magica','adu',.45,1.1), g('pop','col',.5,1.3), g('pop','col',.5,2.0),
  g('pop','col',.5,2.6), g('magica','col',.35,2.8), g('soca','ter',.35,.3), g('impacto','deg',.55,.1), *v('soca','deg',3,.4,.2,.1),
  *v('pop','deg',4,.4,.35,.1), g('chuva','agu',.5,0), g('magica','agu',.35,1.6), g('impacto','iro',.35,1.8), g('pop','cmt',.5,.1),
  g('passaros','cmt',.3,0)]
dois(P,ev)
