import os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from doisfinais import dois
def ev(g,t):
  t['zero']=0
  v=lambda s,k,n,vol,a=0,d=.2:[g(s,k,vol,a+i*d) for i in range(n)]
  return [g('passaros','zero',.3,0), *v('pop','zero',3,.5,.2,.08), g('impacto','ini',.4,1.3), g('alerta','ini',.25,1.75), g('pop','pov',.45,.1),
  g('estalo','pov',.35,2.7), g('whoosh','ame',.45,0), g('vento','ame',.4,0), g('faisca','sol',.35,.5), g('vento','noi',.55,0),
  *v('estalo','noi',5,.4,.6,.12), g('impacto','noi',.35,1.0), g('magica','gua',.45,1.3), *v('soca','mur',3,.45,.1,.13), *v('whoosh','dia',4,.3,.3,.35),
  g('magica','dia',.3,.6), g('grilos','nte',.4,0), *v('whoosh','nte',4,.28,.6,.4), g('impacto','den',.4,.3), g('impacto','ped',.6,.15),
  *v('soca','ped',4,.5,.3,.07), *v('soca','ped',5,.5,1.65,.06), g('whoosh','ped',.45,3.05), *v('soca','ped',2,.5,4.7,.1), g('chuva','cho',.5,0),
  *v('gota','cho',5,.45,.5,.3), g('whoosh','inc',.45,0), g('passaros','inc',.4,0), g('pop','ant',.4,.1), g('bolhas','tit',.3,.4),
  g('splash','tit',.3,1.5), g('impacto','tit',.4,3.2), *v('splash','can',4,.4,.5,.4), *v('soca','can',4,.45,.9,.3), *v('pop','can',8,.38,2.7,.1),
  g('grilos','gel',.4,0), g('bolhas','gel',.3,.5), g('magica','gel',.35,2.1), g('splash','lod',.35,.2), *v('soca','lod',4,.45,.5,.3),
  g('magica','lod',.35,1.1), g('impacto','mil',.4,.6), *v('pop','bat',6,.5,1.4,.08), g('magica','bat',.4,1.5), *v('pop','tip',6,.4,.1,.06),
  g('pop','tip',.55,1.6), g('pop','tip',.55,2.2), g('pop','tip',.55,3.1), *v('soca','esp',6,.4,.8,.1), g('vento','esp',.4,1.4),
  g('grilos','con',.3,0), *v('estalo','con',5,.5,.5,.12), *v('splash','pis',6,.4,.9,.33), *v('soca','pis',6,.4,.9,.33), g('faisca','sec',.3,.5),
  g('magica','sec',.35,1.0), g('pop','chu',.5,.1), g('impacto','chu',.35,1.3), g('passaros','qui',.35,0), *v('whoosh','qui',3,.3,.8,.4),
  *v('pop','pla',7,.5,.2,.1), g('impacto','iro',.3,1.0), g('pop','cmt',.5,.1), g('passaros','cmt',.3,0)]
dois(P,ev)
