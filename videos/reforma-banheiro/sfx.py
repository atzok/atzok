import json,subprocess,concurrent.futures as cf
X={"impacto":("Heavy ceramic object landing on tile floor, short solid thud, dry",1),
"clique":("Single light switch click, close, dry",.6),
"zumbido":("Old light bulb electric buzz flicker",2),
"rangido":("Plastic tank creaking and rattling on wall",1.6),
"trena":("Metal tape measure extending quickly and locking",1.2),
"pano":("Wet cloth scrubbing tile squeaky",1.5),
"trombone":("Comic sad trombone short fail",1.6),
"demolicao":("Quick demolition, tiles and bricks crashing and collapsing",2),
"tijolo":("Bricks stacking fast with mortar scrape",2),
"escorrega":("Cartoon slip on wet floor with whoosh and squeak",1.3),
"azulejos":("Fast cascade of ceramic tiles snapping into place one after another, rhythmic clicks",2.5),
"buzina":("Short comedic wrong answer buzzer",.8),
"descarga":("Toilet flush short",2.2),
"rolo":("Paint roller rolling wet paint on wall",1.8),
"madeira":("Wooden cabinet snapping into place, solid thunk",1),
"escova":("Brushing teeth quickly",2),
"argolas":("Shower curtain rings sliding on metal rod",1.5),
"agua":("Shower water running and draining into a floor drain",3),
"batidas":("Two quick taps of a small metal basket on a bin",1),
"brilho":("Magical sparkle shimmer reveal, bright chimes",2.5),
"folhas":("Leaves rustling softly",1.5),
"giro":("Fast whoosh transition",.9),
"reverso":("Reverse whoosh riser, rewinding",1.8)}
def g(k):
  t,d=X[k]
  subprocess.run(['curl','-s','-m','90','-X','POST','https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128','-H','xi-api-key: x','-H','Content-Type: application/json','-d',json.dumps({"text":t,"duration_seconds":max(d,.5),"prompt_influence":.5}),'-o',f'sfx/{k}.mp3'])
  b=open(f'sfx/{k}.mp3','rb').read(); return k,len(b),b[:150] if b[:1]==b'{' else 'ok'
def mus():
  subprocess.run(['curl','-s','-m','170','-X','POST','https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128','-H','xi-api-key: x','-H','Content-Type: application/json','-d',json.dumps({"prompt":"Playful groovy Brazilian samba-funk instrumental, pandeiro, cavaquinho, funky bass, light percussion, comedic mischievous mood, 105 bpm, steady energy, no vocals, background for a fast voice-over","music_length_ms":72000,"force_instrumental":True}),'-o','sfx/musica.mp3'])
  b=open('sfx/musica.mp3','rb').read(); return 'musica',len(b),b[:200] if b[:1]==b'{' else 'ok'
with cf.ThreadPoolExecutor(4) as e:
  f=e.submit(mus)
  for r in e.map(g,X): print(*r)
  print(*f.result())
