<p align="center">
  <img src="imagens/capa.png" width="300" alt="Capa do podcast Café com Commit">
</p>

# Café com Commit: podcast produzido com IA

Episódio de podcast **inteiramente produzido com inteligência artificial**, do roteiro à edição, seguindo uma esteira de prompts em que cada etapa do processo criativo tem o seu pedido. Projeto do Desafio de Projeto da DIO, inspirado no [projeto do Expert Felipe Aguiar](https://github.com/felipeAguiarCode/prompts-for-podcast-generate-by-ia).

**🎧 Ouça o episódio editado:** [`audio/podcast_editado.mp3`](audio/podcast_editado.mp3) (4 min 27 s). No GitHub, abra o arquivo e clique em *View raw* ou *Download* para tocar.

| | |
|---|---|
| **Podcast** | Café com Commit |
| **Episódio 1** | IA no dia a dia do dev |
| **Apresentadores** | Ana e Léo, duas vozes sintéticas em português |
| **Duração** | 4 min 27 s |

![Forma de onda do episódio](imagens/forma_de_onda.png)

## Sobre o episódio

Ana e Léo conversam sobre como usar IA nos estudos e no trabalho **sem virar dependente**:

- **Estudar:** a IA como professora, não como cola. Peça explicações e exemplos, e não a resposta pronta.
- **Programar:** entender mensagens de erro, revisar código e escrever testes. Como a IA erra com confiança, tudo deve ser testado e conferido.
- **Portfólio:** README bem feito, prints e decisões documentadas, dizendo com honestidade onde a IA ajudou.
- **Segurança:** nunca colar senhas, chaves de API ou dados pessoais numa IA, nem subir isso para o GitHub.

O roteiro completo está em [`roteiro/roteiro.md`](roteiro/roteiro.md).

## Como foi feito: a esteira de prompts

| Etapa | Na aula | Neste projeto |
|---|---|---|
| Nome e roteiro | ChatGPT | **Claude** (prompts 1 a 3) |
| Vozes | ElevenLabs | **edge-tts**, vozes neurais da Microsoft: Francisca (Ana) e Antonio (Léo) |
| Capa | Midjourney | **Python + Pillow**, a partir do prompt de capa |
| Edição e trilha | CapCut | **Python + ffmpeg**, com trilha original sintetizada |

Todos os prompts, etapa por etapa, estão em [`prompts/prompts.md`](prompts/prompts.md).

**Por que essas ferramentas?** Elas são gratuitas, dispensam conta e, principalmente, deixam o processo **reproduzível**: com um comando, o episódio é gerado de novo a partir do roteiro. Para mudar uma fala, basta editar o `roteiro.md` e rodar o script.

### Edição
- Vinheta de abertura de cerca de 5 s, com as vozes entrando antes de ela terminar.
- Pausas de 0,35 s entre falas e de 0,55 s quando muda o apresentador.
- Trilha de fundo **cerca de 27 dB abaixo das vozes**, com fade de entrada e de saída.
- Vinheta de encerramento.
- Volume normalizado para **−16 LUFS**, o padrão de podcast. O resultado medido foi −16,7 LUFS, com pico de −1,9 dB.
- A trilha é **original**, sintetizada no script: um arpejo em dó maior na vinheta e um pad com os acordes Lá menor, Fá, Dó e Sol no fundo. Não usei nenhuma música com direitos autorais.

O arquivo [`audio/vozes_sem_edicao.mp3`](audio/vozes_sem_edicao.mp3) traz só as vozes, sem edição. Ele serve para comparar com a versão editada.

## Como reproduzir

Requer Python 3.11+ e conexão com a internet, porque as vozes são geradas online.

```bash
pip install edge-tts imageio-ffmpeg numpy pillow

python producao/produzir_podcast.py   # gera audio/podcast_editado.mp3 a partir do roteiro
python producao/gerar_capa.py         # gera imagens/capa.png
```

## O que aprendi

- **Escrever para ser ouvido é diferente de escrever para ser lido.** Frases curtas, sem parênteses nem siglas, e pontuação no lugar certo fazem a voz sintética soar muito mais natural.
- **Uma esteira de prompts**, com um pedido por etapa, dá muito mais controle do que um prompt gigante pedindo tudo de uma vez.
- **Áudio também tem métricas:** LUFS para o volume percebido, pico para evitar distorção e a diferença em dB entre a trilha e a voz.
- **Automatizar a produção** permite refazer o episódio inteiro em segundos depois de qualquer ajuste no roteiro.

## Estrutura

```
├── audio/
│   ├── podcast_editado.mp3     episódio final, editado
│   └── vozes_sem_edicao.mp3    só as vozes, sem edição
├── roteiro/roteiro.md          roteiro final (fonte única para gerar as vozes)
├── prompts/prompts.md          os prompts de cada etapa
├── producao/
│   ├── produzir_podcast.py     vozes + trilha + edição + normalização
│   └── gerar_capa.py           capa do episódio
├── imagens/                    capa e forma de onda
└── README.md
```

> As vozes de Ana e Léo são **sintéticas**: não representam pessoas reais.
