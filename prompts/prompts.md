# Prompts usados na produção

A produção seguiu uma esteira de prompts, como na aula: cada etapa do processo criativo tem o seu pedido. Os pedidos foram executados com o **Claude** (pelo Claude Code, um agente de IA que também roda os scripts de áudio e imagem). Os prompts de texto funcionam igualmente no ChatGPT.

> **Transparência:** nesta produção, as etapas de texto (1 a 3) foram feitas numa única passada pelo agente, a partir do tema escolhido, *IA no dia a dia do dev*. Os prompts abaixo registram o que cada etapa pede e servem como receita para refazer o processo em qualquer IA. As etapas 4 a 6 correspondem exatamente aos scripts da pasta `producao/`.

---

## 1. Nome do podcast e do episódio

> Crie 5 nomes curtos para um podcast brasileiro sobre carreira e estudo em programação, voltado para quem está começando. O tom é leve, de conversa entre amigos. Os nomes devem misturar o universo do café (o "combustível" do dev) com um termo de programação. Para cada nome, sugira também o título do episódio 1, sobre **IA no dia a dia do dev**.

**Nome usado:** *Café com Commit*. Episódio 1: *IA no dia a dia do dev*.

## 2. Roteiro

> Escreva o roteiro do episódio 1 do podcast "Café com Commit", com cerca de 5 minutos de fala (por volta de 650 palavras).
>
> **Formato:** diálogo entre dois apresentadores, **Ana** e **Léo**. Cada fala começa com o nome em maiúsculas seguido de dois-pontos (`ANA:` / `LÉO:`), uma fala por linha.
>
> **Estrutura:**
> 1. Abertura com o nome do podcast e o tema.
> 2. Estudar com IA: usar como professora, não como cola. Inclua um exemplo de prompt que peça explicação em vez da resposta.
> 3. Programar com IA: entender erros, revisar código, escrever testes. Inclua o alerta de que a IA erra com confiança, e que é preciso testar e conferir.
> 4. Portfólio: README com problema, execução, prints e aprendizados. Diga com honestidade onde a IA ajudou.
> 5. Segurança: nunca colar senhas, chaves de API ou dados pessoais. Use dados fictícios.
> 6. Resumo em três dicas e encerramento.
>
> **Regras:**
> - Linguagem falada, natural, em português do Brasil.
> - Frases curtas, porque serão lidas por uma voz sintética.
> - Sem jargão sem explicação, sem promessas exageradas.
> - No encerramento, avise que o episódio foi produzido com IA.

## 3. Revisão para voz sintética

> Revise o roteiro para ser lido por text-to-speech:
> - Troque siglas difíceis de pronunciar por palavras.
> - Evite parênteses, listas e símbolos.
> - Deixe cada fala com no máximo três frases.
> - Use pontuação (vírgulas, pontos e reticências) para criar pausas naturais.
>
> Mantenha o conteúdo e o tom.

O resultado final está em [`roteiro/roteiro.md`](../roteiro/roteiro.md).

## 4. Vozes

> Para cada fala do roteiro, gere o áudio com uma voz neural em português do Brasil: **Ana** com `pt-BR-FranciscaNeural` e **Léo** com `pt-BR-AntonioNeural`, com a velocidade 4% acima do normal. Salve uma faixa por fala, na ordem.

Ferramenta: biblioteca **edge-tts** (vozes neurais da Microsoft), no lugar do ElevenLabs da aula. Script: [`producao/produzir_podcast.py`](../producao/produzir_podcast.py).

## 5. Edição

> Monte o episódio:
> - Uma vinheta de abertura curta, de cerca de 5 segundos, com as vozes entrando antes de ela terminar.
> - Pausas de 0,35 s entre falas e de 0,55 s quando muda o apresentador.
> - Uma trilha de fundo bem baixa, cerca de 27 dB abaixo, durante as falas, com fade de entrada e de saída.
> - Uma vinheta de encerramento.
>
> Normalize o volume para −16 LUFS, padrão de podcast, com pico máximo de −1,5 dB. Exporte em MP3. A trilha deve ser original, sintetizada, para não usar música com direitos autorais.

Ferramenta: **Python + ffmpeg**, no lugar do CapCut da aula. A trilha é sintetizada no próprio script: um arpejo em dó maior na vinheta e um pad com os acordes Lá menor, Fá, Dó e Sol no fundo.

## 6. Capa

> Crie a capa quadrada (1400 × 1400) do podcast "Café com Commit":
> - Fundo marrom-café escuro com um brilho suave no centro.
> - No centro, uma xícara em traço simples, cor creme, e o vapor desenhado como um gráfico de branches do git, com bolinhas de commit em laranja e verde.
> - Embaixo, o nome do podcast em destaque e "Ep. 1 · IA no dia a dia do dev" em laranja.
> - Estilo flat, minimalista, sem texto além desses.

Ferramenta: **Python + Pillow**, desenhando a capa com formas, no lugar do Midjourney da aula. Script: [`producao/gerar_capa.py`](../producao/gerar_capa.py). O mesmo prompt pode ser usado no Midjourney ou em outra IA de imagem.
