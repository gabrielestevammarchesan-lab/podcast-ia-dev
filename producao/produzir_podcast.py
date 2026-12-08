"""Produz o episódio a partir do roteiro.

Uso: python producao/produzir_podcast.py

1. Lê roteiro/roteiro.md (linhas "ANA: ..." e "LÉO: ...").
2. Gera a voz de cada fala com o edge-tts (vozes neurais pt-BR da Microsoft).
3. Sintetiza uma trilha original: vinheta de abertura, fundo suave e vinheta de encerramento.
4. Monta a linha do tempo, mistura e normaliza o volume (-16 LUFS, padrão de podcast).
5. Salva audio/vozes_sem_edicao.mp3 e audio/podcast_editado.mp3.
"""
import asyncio
import re
import subprocess
from pathlib import Path

import edge_tts
import imageio_ffmpeg
import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
TAXA = 24000
VOZES = {"ANA": "pt-BR-FranciscaNeural", "LÉO": "pt-BR-AntonioNeural"}
PAUSA_FALAS = 0.35      # segundos entre falas
PAUSA_TROCA = 0.55      # quando muda o apresentador


def ler_roteiro():
    falas = []
    for linha in (RAIZ / "roteiro" / "roteiro.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(ANA|LÉO):\s*(.+)$", linha.strip())
        if m:
            falas.append((m.group(1), m.group(2)))
    return falas


async def gerar_vozes(falas, pasta):
    pasta.mkdir(parents=True, exist_ok=True)
    arquivos = []
    for i, (quem, texto) in enumerate(falas, start=1):
        destino = pasta / f"{i:02d}_{quem.lower()}.mp3"
        if not destino.exists():
            await edge_tts.Communicate(texto, VOZES[quem], rate="+4%").save(str(destino))
        arquivos.append(destino)
    return arquivos


def decodificar(arquivo):
    bruto = subprocess.run([FFMPEG, "-v", "error", "-i", str(arquivo), "-f", "s16le", "-ac", "1", "-ar", str(TAXA), "-"],
                           capture_output=True, check=True).stdout
    return np.frombuffer(bruto, dtype=np.int16).astype(np.float32) / 32768


def nota(freq, duracao, volume=1.0, ataque=0.01, decaimento=2.5):
    t = np.arange(int(duracao * TAXA)) / TAXA
    onda = np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * 2 * freq * t) + 0.12 * np.sin(2 * np.pi * 3 * freq * t)
    envelope = np.minimum(t / ataque, 1) * np.exp(-t * decaimento)
    return volume * onda * envelope


def hz(nome):
    notas = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}
    letra, oitava = nome[0], int(nome[-1])
    return 440 * 2 ** ((notas[letra] + 12 * (oitava - 4)) / 12)


def vinheta(notas_arpejo, acorde, duracao=5.0):
    saida = np.zeros(int(duracao * TAXA))
    for i, n in enumerate(notas_arpejo):          # arpejo tipo "sino"
        inicio = int(i * 0.18 * TAXA)
        som = nota(hz(n), duracao - i * 0.18, volume=0.22, decaimento=1.6)
        saida[inicio:inicio + len(som)] += som[: len(saida) - inicio]
    inicio = int(len(notas_arpejo) * 0.18 * TAXA)
    for n in acorde:                               # acorde final sustentado
        som = nota(hz(n), duracao - len(notas_arpejo) * 0.18, volume=0.14, ataque=0.05, decaimento=0.9)
        saida[inicio:inicio + len(som)] += som[: len(saida) - inicio]
    fade = int(0.6 * TAXA)
    saida[-fade:] *= np.linspace(1, 0, fade)
    return saida


def fundo(duracao):
    """Pad suave com a progressão Am - F - C - G, 4 segundos por acorde."""
    acordes = [["A2", "C3", "E3", "A3"], ["F2", "A2", "C3", "F3"], ["C3", "E3", "G3", "C4"], ["G2", "B2", "D3", "G3"]]
    bloco = 4.0
    n = int(bloco * TAXA)
    t = np.arange(n) / TAXA
    envelope = np.minimum(t / 0.8, 1) * np.minimum((bloco - t) / 0.8, 1)
    blocos = []
    for acorde in acordes:
        som = sum(np.sin(2 * np.pi * hz(x) * t) + 0.5 * np.sin(2 * np.pi * hz(x) * 1.003 * t) for x in acorde)
        blocos.append(som * envelope / len(acorde))
    ciclo = np.concatenate(blocos)
    repeticoes = int(np.ceil(duracao * TAXA / len(ciclo)))
    return np.tile(ciclo, repeticoes)[: int(duracao * TAXA)]


def db(valor):
    return 10 ** (valor / 20)


def exportar(sinal, destino, normalizar):
    destino.parent.mkdir(parents=True, exist_ok=True)
    pcm = (np.clip(sinal, -1, 1) * 32767).astype(np.int16).tobytes()
    filtros = ["-af", "loudnorm=I=-16:TP=-1.5:LRA=11"] if normalizar else []
    subprocess.run([FFMPEG, "-v", "error", "-y", "-f", "s16le", "-ar", str(TAXA), "-ac", "1", "-i", "-",
                    *filtros, "-ar", "44100", "-codec:a", "libmp3lame", "-b:a", "128k",
                    "-metadata", "title=Café com Commit - Ep. 1: IA no dia a dia do dev",
                    "-metadata", "artist=Café com Commit", "-metadata", "comment=Produzido com IA. Vozes sintéticas.",
                    str(destino)], input=pcm, check=True)


def main():
    falas = ler_roteiro()
    print(f"{len(falas)} falas no roteiro")
    arquivos = asyncio.run(gerar_vozes(falas, RAIZ / "build" / "falas"))

    # trilha de vozes, com pausas entre as falas
    partes, anterior = [], None
    for (quem, _), arq in zip(falas, arquivos):
        if anterior is not None:
            partes.append(np.zeros(int((PAUSA_TROCA if quem != anterior else PAUSA_FALAS) * TAXA)))
        partes.append(decodificar(arq))
        anterior = quem
    vozes = np.concatenate(partes)
    exportar(vozes, RAIZ / "audio" / "vozes_sem_edicao.mp3", normalizar=False)

    # linha do tempo da edição
    abertura = vinheta(["C5", "E5", "G5", "B5", "D6"], ["C4", "E4", "G4", "B4"])
    encerramento = vinheta(["D6", "B5", "G5", "E5", "C5"], ["C4", "G4", "C5"])
    inicio_vozes = 3.6
    fim_vozes = inicio_vozes + len(vozes) / TAXA
    total = fim_vozes + 1.0 + len(encerramento) / TAXA
    mix = np.zeros(int(total * TAXA))

    def colocar(sinal, inicio_s, ganho=1.0):
        i = int(inicio_s * TAXA)
        mix[i:i + len(sinal)] += sinal[: len(mix) - i] * ganho

    colocar(abertura, 0.0, db(-4))
    colocar(vozes, inicio_vozes)
    trilha = fundo(fim_vozes - 2.0 + 1.0)
    rampa = int(2.0 * TAXA)
    trilha[:rampa] *= np.linspace(0, 1, rampa)
    trilha[-rampa:] *= np.linspace(1, 0, rampa)
    colocar(trilha, 2.0, db(-27))                  # fundo baixo, sem disputar com as vozes
    colocar(encerramento, fim_vozes + 1.0, db(-4))

    destino = RAIZ / "audio" / "podcast_editado.mp3"
    exportar(mix / max(1.0, np.abs(mix).max()), destino, normalizar=True)
    print(f"Vozes: {len(vozes) / TAXA:.1f} s | Episódio editado: {total:.1f} s -> {destino.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
