import os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from doisfinais import dois
def ev(g,t):
  t['zero']=0
  v=lambda s,k,n,vol,a=0,d=.2:[g(s,k,vol,a+i*d) for i in range(n)]
  return [g('passaros','zero',.3,0), g('estalo','zero',.3,.5), g('impacto','can',.5,1.1), g('whoosh','eur',.45,0), g('passaros','eur',.4,0),
  g('galinha','eur',.3,1), g('pop','sab',.4,.1), g('alerta','sab',.22,1.6), g('impacto','met',.5,.1), g('vento','met',.3,.8),
  g('estalo','pra',.4,.3), g('bolhas','pra',.45,1.9), g('bolhas','pra',.4,2.5), g('magica','ide',.5,.7), g('whoosh','tre',.4,.1),
  g('impacto','tre',.5,1.8), *v('soca','tre',3,.45,1.9,.22), *v('whoosh','tri',3,.3,.4,.5), g('pop','tri',.55,1.8), g('magica','tri',.3,1.9),
  *v('estalo','ave',5,.35,.4,.35), g('pop','ave',.5,2.1), g('impacto','nad',.4,1.0), g('whoosh','gad',.3,.2), *v('soca','gad',4,.3,.4,.35),
  *v('pop','gad',5,.5,1.9,.12), g('whoosh','ro1',.5,.9), *v('pop','ro1',6,.4,2.7,.07), *v('pop','ro2',6,.4,1.0,.07), *v('pop','ro3',6,.4,1.2,.07),
  g('magica','ro3',.4,1.4), g('pop','con',.45,.1), g('impacto','ant',.35,.3), g('impacto','ago',.5,.1), g('magica','ago',.4,.2),
  g('pop','rai',.35,.4), *v('pop','bic',5,.4,.2,.15), g('magica','bic',.45,2.1), *v('gota','bic',5,.3,2.4,.22), *v('soca','ara',8,.45,.2,.5),
  *v('estalo','ara',3,.3,1.0,1.1), *v('estalo','com',4,.35,.5,.3), g('magica','com',.4,.9), *v('soca','qui',3,.5,1.8,.3), *v('pop','cnt',4,.5,.3,.07),
  *v('pop','cnt',4,.5,1.7,.07), g('whoosh','cnt',.4,3.0), g('whoosh','rdt',.55,.5), *v('soca','rdt',3,.5,1.4,.06), g('impacto','iro',.35,2.5),
  g('pop','cmt',.5,.1), g('passaros','cmt',.3,0)]
dois(P,ev)
