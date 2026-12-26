# ROTEIRO — IND-T2-02 · IFR de Cutler

| Campo | Valor |
|---|---|
| **Série** | Série dos Indicadores Técnicos · família **Osciladores e Momentum** (T2) |
| **Formato** | **2:00** (feed vertical / busca) · tolerável 1:40–2:05 |
| **Trilha** | A (canal aberto) · aquisição |
| **Palavra-chave** | `IFR de Cutler` (início do título) |
| **Analogia** | **Memória curta que esquece o passado** — descarta velhos pregões, foco no recente |
| **Prompt base** | `../../estrategia/PROMPT_BASE_NIGHTCAFE.md` |
| **Referência de formato** | `../IND-F3-01-ROE/ROTEIRO.md` (ritual de 5 blocos, D36) |
| **Fonte técnica** | `veredito-api/.../indicadores/tecnicos/rsi.py` (`RsiCutler`, usa média móvel simples em vez de Wilder; escala 0–100, saída `30`/`70`) |
| **Sessão do canal** | `Reversão e Momento — indicadores técnicos` (planejada — D37) |
| **Personalidade na família** | O **mais sensível** da família: reage rápido, mas pode gerar mais sinais falsos. |
| **Exemplos (bloco 3/4)** | Dentista autônomo (D) — funciona; cancelamento isolado (D) — falha — `BANCO_EXEMPLOS_MICRONEGOCIOS.md` |

## NOTAS DE EDIÇÃO

Ver `NOTAS_EDICAO.md` nesta pasta.

## B1 — GANCHO (0:00 – 0:15)

| Áudio | Vídeo |
|---|---|
| "E se o termômetro de fôlego esquecesse o que aconteceu ontem?" | `overlays/ficha.png` entra por baixo |
| "Essa é a diferença do IFR de Cutler." | Lettering `CUTLER` · **pausa 3 s** |

**Tempo:** 15 s · 2 takes · 19 palavras

## B2 — FICHA (0:15 – 0:45)

Dando um jeito de enxergar isso de perto.

| Áudio | Vídeo |
|---|---|
| "Ficha: IFR (ou RSI) de Cutler. Indicador técnico." | `overlays/ficha.png` — nome por cima |
| "Família Osciladores e Momentum. Plano Básico do Veredito Invest." | Lettering `BÁSICO` |
| "Igual ao Clássico, mas usa média móvel simples em vez de Wilder." | Infográfico `SMA (14) em vez de EMA · 14 PREGÕES` · **pausa 3 s** |
| "A escala é a mesma: zero a cem. Saída em 30 e 70." | `escala-rsi.png` · lettering `0–100 · 30/70` |
| "A linha treme mais porque tem memória curta." | Curva mais serrilhada que Clássico |
| "Ele não diz se o negócio é bom." | Lettering `NÃO MEDE O NEGÓCIO` |

**Tempo:** 30 s · 2 takes · 58 palavras

## B3 — QUANDO FUNCIONA (0:45 – 1:15)

Quando ele funciona:
- quando dá certo e existe onde você nunca imaginou

| Áudio | Vídeo |
|---|---|
| "O dentista autônomo teve 3 dias seguidos de consultas canceladas." | `overlays/sucesso-1.png` |
| "Cutler, de memória curta, sentiu a queda na hora: virou no dia 3." | `overlays/sucesso-1.png` · **pausa 2 s** |
| "O Clássico, de memória longa, só apitou no dia 15 — o dobro do tempo." | `overlays/sucesso-1.png` · **pausa 2 s** |
| "Cutler avisou quando ainda dava tempo de reagir." | `overlays/sucesso-1.png` |
| "Para quem vive do dia a dia, essa antecedência é o que importa." | Texto `MEMÓRIA CURTA = SINAL MAIS CEDO` |

**Tempo:** 30 s · 2 takes · 59 palavras

## B4 — QUANDO FALHA (1:15 – 1:45)

`overlays/quando-engana.png`

Quando ele engana.
- o tiro que sai por todas as culatas:

| Áudio | Vídeo |
|---|---|
| "Num outro dia, o dentista cancelou uma única consulta em cima da hora." | `overlays/falha-1.png` |
| "Cutler despencou para 35 no dia seguinte — mas era um susto, não uma tendência." | `overlays/falha-1.png` · **pausa 2 s** |
| "Memória curta também escuta o barulho: um dia isolado parece virada." | Lettering `SUSTO ≠ MUDANÇA` |
| "No pregão seguinte, a linha voltou para cima." | `overlays/falha-1.png` |
| "Sem 15 pregões de histórico, ele nem aparece." | Lettering `MÍN. 15 PREGÕES (14 + 1)` · **pausa 2 s** |

**Tempo:** 30 s · 2 takes · 55 palavras

## B5 — AVISO E FECHO (1:45 – 2:00)

| Áudio | Vídeo |
|---|---|
| — | Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO` · **6 s sem voz** |
| "Cutler reage rápido. Mas atenção ao barulho." | Lettering `MAIS REATIVO = MAIS RUÍDO` |

**Tempo:** 15 s · 1 take · 7 palavras

## Timing

| Bloco | Início | Duração | Palavras | Derivado (120 ppm) | ppm | Tela sem voz |
|---|---|---|---|---|---|---|
| B1 | 0:00 | 0:15 | 19 | 10 s | 114 | 5 s |
| B2 | 0:15 | 0:30 | 58 | 30 s | 116 | 0 s |
| B3 | 0:45 | 0:30 | 59 | 30 s | 118 | 0 s |
| B4 | 1:15 | 0:30 | 55 | 30 s | 110 | 0 s |
| B5 | 1:45 | 0:15 | 7 | 5 s | 84 | 10 s |
| | **Total** | **2:00** | **198** | **~105 s fala** | **~113 ppm** | **~15 s** |

## Texto corrido para decorar

E se o termômetro de fôlego esquecesse o que aconteceu ontem? Essa é a diferença do IFR de Cutler.

Ficha: IFR (ou RSI) de Cutler. Indicador técnico. Família Osciladores e Momentum. Plano Básico do Veredito Invest. Ele é igual ao Clássico, mas usa média móvel simples em vez de Wilder. A escala é a mesma: zero a cem. Saída em 30 e 70. Ele não diz se o negócio é bom.

**QUANDO FUNCIONA:**
O dentista autônomo teve 3 dias seguidos de consultas canceladas. Cutler, de memória curta, sentiu a queda na hora: virou no dia 3. O Clássico, de memória longa, só apitou no dia 15 — o dobro do tempo. Para quem vive do dia a dia, essa antecedência é o que importa.

**QUANDO FALHA:**
Num outro dia, o dentista cancelou uma única consulta em cima da hora. Cutler despencou para 35 no dia seguinte — mas era um susto, não uma tendência. Memória curta também escuta o barulho: um dia isolado parece virada. Sem 15 pregões de histórico, ele nem aparece.

Cutler reage rápido. Mas atenção ao barulho.

## IMAGENS — MANIFESTO

| Imagem | Arquivo | Descrição |
|---|---|---|
| Ficha | overlays/ficha.png | Tabela campo/valor 2-col, transparente, com balança e velas |

## Metadados (YouTube)

**Palavra-chave:** `IFR de Cutler` (início do título)

**Título (58 car.):** `IFR de Cutler: o termômetro que esquece o passado`

**Thumbnail:** `MEMÓRIA CURTA` (14 car.) · layout da família Osciladores e Momentum · arquivo: `thumbnail.png` (1008×1792, gerada pela skill)

**Descrição:**

```
O IFR de Cutler é igual ao Clássico, mas usa média móvel simples — mesma escala de zero a cem, saída em 30 e 70. Isso faz a linha tremer mais: bom para quem quer sinal mais cedo, mas pode gerar mais sinais falsos.

Funciona bem quando: tendências mudam rápido e o espectador quer reagir antes (dentista com 3 dias seguidos de cancelamentos)
Falha quando: um cancelamento isolado gera sinal falso, ou histórico curto impede o cálculo

00:00 A pergunta
00:15 Ficha e SMA em vez de EMA
00:45 Memória curta vs longa
01:15 Barulho vs sinal
01:45 Educação · Não recomendação

Conteúdo educacional. Não sou analista CNPI e não faço recomendação de compra ou venda. O Veredito Invest é uma calculadora de indicadores técnicos e fundamentalistas de mercado — não constitui recomendação de investimento nem aconselhamento financeiro. Os exemplos são ilustrativos para ensinar: não são projeção nem simulação para o seu caso.

Assista na sessão Reversão e Momento: [link da playlist]

#IFRCutler #IFR #RSI #indicadorestecnicos #educacaofinanceira
```