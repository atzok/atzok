"""Master para os episódios da UNRELEASED (demo sem master -> pronta para o Reels), toda no ffmpeg.

Cadeia (decidida pela análise da BEAT CHIC CHILLZIN contra masters lançados do Ätzøk: Kitchen e
Jazzy da DSRPTV e Spacial Keys da Bliss, todas perto de -10 LUFS):
  1. passa-alta 22 Hz, 24 dB/oitava: tira o infragrave que só come espaço do limitador
  2. EQ: menos sub (shelf 55 Hz) e menos embolo (130 Hz), um pouco de médio (1,1 kHz),
     menos aspereza (3,5 kHz) e um tiquinho menos de brilho no topo (12 kHz)
  3. harmônicos do grave em paralelo: o grave passa por uma saturação suave e só os
     harmônicos (100-500 Hz) voltam, baixinho; assim o grave "aparece" no alto-falante do
     celular, que não toca 40 Hz
  4. compressor só no grave (abaixo de 120 Hz, 4:1, ataque 6 ms): o ataque do bumbo passa e o
     corpo do sub segura; sem isso o sub empurra o limitador e ele abaixa a música inteira a cada batida
  5. compressor leve de cola (o demo já sai do projeto limitado em -0,3 dBFS): só nos trechos cheios
  6. clipper duro e limitador, os dois a 4x (176,4 kHz). O limitador pega até 2,5 dB de pico e o
     clipper só raspa o que passa disso; entre os dois o sinal volta para a banda de áudio, para
     o pico real ficar abaixo de -1 dBTP. O ganho é ajustado em rodadas até bater o alvo de loudness.
     Escolha medida (trecho 2:10-3:10 a -10,5 LUFS): o limitador abaixa médios e agudos 2,6 dB no
     p90, a distorção do clipper fica 20 dB abaixo do sinal no p90; o clipper sozinho distorcia
     muito mais, e o tanh colore a música inteira
O trecho é processado com 5 s antes e depois (o compressor e o limitador já entram "quentes")
e cortado no fim.
Uso: python3 master.py ENTRADA INICIO_S DURACAO_S SAIDA.wav [ALVO_LUFS=-10.5]
"""
import subprocess
import sys

FOLGA = 5.0
COMP_DB = -12.0     # compressor de cola: só os trechos mais cheios (o demo já vem comprimido)
GRAVE_DB = -15.0    # limiar do compressor do grave
TETO = -1.3         # teto do limitador, em dBFS (dá pico real perto de -1,1 dBTP)
FOLGA_LIM = 2.5     # quantos dB de pico o limitador pega antes do clipper entrar


def db(x):
    return 10 ** (x / 20)


def cadeia(ganho):
    return (
        "[0:a]highpass=f=22:poles=2,highpass=f=22:poles=2,"
        "bass=g=-2:f=55:w=0.7,"
        "equalizer=f=130:t=q:w=0.9:g=-2.5,"
        "equalizer=f=1100:t=q:w=0.7:g=1.5,"
        "equalizer=f=3500:t=q:w=1.0:g=-1.5,"
        "treble=g=-1:f=12000:w=0.7,"
        "asplit=2[seco][gr];"
        "[gr]lowpass=f=110:poles=2,lowpass=f=110:poles=2,volume=8dB,asoftclip=type=tanh,"
        "highpass=f=100:poles=2,highpass=f=100:poles=2,lowpass=f=500:poles=2,volume=-15dB[harm];"
        "[seco][harm]amix=inputs=2:normalize=0,"
        "acrossover=split=120:order=4th[lo][hi];"
        "[lo]acompressor=threshold=%.5f:ratio=4:attack=6:release=100:knee=4:detection=peak[lo2];"
        "[lo2][hi]amix=inputs=2:normalize=0,"
        "acompressor=threshold=%.5f:ratio=1.5:attack=30:release=200:knee=6:detection=rms:link=average,"
        "aresample=176400:resampler=soxr,volume=%.2fdB,"
        "asoftclip=type=hard:threshold=1,volume=%.2fdB,"
        "aresample=44100:resampler=soxr:precision=28,aresample=176400:resampler=soxr:precision=28,"
        "alimiter=limit=%.4f:attack=3:release=60:level=0,"
        "aresample=44100:resampler=soxr:precision=28[out]"
    ) % (db(GRAVE_DB), db(COMP_DB), ganho, TETO + FOLGA_LIM, db(TETO))


def mede(caminho, ini=0.0, dur=None):
    cmd = ["ffmpeg", "-hide_banner", "-ss", str(ini)] + (["-t", str(dur)] if dur else []) + \
          ["-i", caminho, "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"]
    txt = subprocess.run(cmd, capture_output=True, text=True).stderr
    linhas = [ln.strip() for ln in txt[txt.rindex("Summary:"):].splitlines()]
    pega = lambda chave: float([ln for ln in linhas if ln.startswith(chave)][0].split()[1])
    return pega("I:"), pega("LRA:"), pega("Peak:")


def processa(src, ini, dur, ganho, destino):
    a0 = max(0.0, ini - FOLGA)
    corte = ini - a0
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a0), "-t", str(dur + corte + FOLGA), "-i", src,
                    "-filter_complex", cadeia(ganho) + ";[out]atrim=start=%.3f:duration=%.3f,asetpts=N/SR/TB[o]" % (corte, dur),
                    "-map", "[o]", "-c:a", "pcm_s24le", destino], check=True)


def main():
    src, ini, dur, destino = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
    alvo = float(sys.argv[5]) if len(sys.argv) > 5 else -10.5
    antes = mede(src, ini, dur)
    print("antes:  %.1f LUFS, LRA %.1f, pico real %+.1f dBTP" % antes)
    ganho = alvo - antes[0] + 4.0      # EQ, compressores e o volume depois do clipper comem uns 4 dB
    for rodada in range(5):
        processa(src, ini, dur, ganho, destino)
        depois = mede(destino)
        print("rodada %d: ganho %+.2f dB -> %.2f LUFS, LRA %.1f, pico real %+.1f dBTP" % ((rodada + 1, ganho) + depois))
        if abs(depois[0] - alvo) < 0.1:
            break
        ganho += (alvo - depois[0]) * 1.1
    print("ok", destino)


if __name__ == "__main__":
    main()
