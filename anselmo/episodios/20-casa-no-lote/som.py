import os,sys;P=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,P+'/../../motor');from doisfinais import dois
def ev(g,t):
  t['zero']=0
  return [g('passaros','zero',.3),g('whoosh','lot',.45),g('pop','lot',.4,.45),g('pop','lot',.4,1.2),g('whoosh','lot',.45,2.4),g('impacto','pro',.55),g('alerta','est',.3,.1)]+[g('impacto','est',.4,.3+i*.3) for i in range(4)]+[
  g('soca','fre',.4,.3),g('estalo','lad',.4,.3),g('estalo','lad',.35,.9),g('impacto','fun',.4,.6),g('pop','ago',.45,.1),g('whoosh','enc',.5,.25),g('soca','enc',.45,1.1),g('magica','enc',.4,2.7),g('pop','mes',.4,.1),g('passaros','apa',.5),g('magica','apa',.45,.5),
  g('alerta','lei',.25,.1),g('whoosh','jan',.4,1.9),g('estalo','jan',.45,2.4),g('impacto','pre',.4,.1),g('pop','per',.5,.1),g('passaros','nor',.35),g('magica','sol',.45,.1),g('pop','sal',.45,.1),g('pop','sal',.45,.8),g('pop','sal',.45,1.4),g('magica','tud',.4,.2),
  g('whoosh','sob',.5,1.3),g('impacto','sob',.45,2.2),g('pop','dos',.4,.4),g('pop','jun',.45,.25),g('pop','jun',.45,.9),g('pop','jun',.45,1.55),g('gota','jun',.45,2.2),g('bolhas','jun',.3,2.5),g('gota','men',.4,.1),g('soca','men',.5,1.1),g('magica','dor',.4,.1),
  g('whoosh','mur',.4,1.6),g('passaros','mur',.35),g('soca','frt',.45,1.0),g('whoosh','frt',.4,1.2),g('chuva','beb',.5),g('gota','beb',.45,.3),g('pop','arv',.5,.4),g('passaros','arv',.4),g('galinha','fnd',.5,.3),
  g('pop','pux',.5,.1)]+[g('pop','fam',.42,.15+i*.3) for i in range(4)]+[g('estalo','tam',.38,.1+i*.22) for i in range(8)]+[g('impacto','tam',.5,1.85),g('whoosh','vaz',.45),g('magica','vaz',.45,.4),g('whoosh','dep',.4),g('impacto','dep',.45,.55),g('passaros','red',.5),g('estalo','red',.25,.5),g('pop','cmt',.5,.1)]
dois(P,ev)
