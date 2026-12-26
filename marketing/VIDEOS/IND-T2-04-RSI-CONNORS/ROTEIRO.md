# ROTEIRO — IND-T2-04 · IFR de Connors

| Campo | Valor |
|---|---|
| **Série** | Série dos Indicadores Técnicos · família **Osciladores e Momentum** (T2) |
| **Formato** | **2:00** (feed vertical / busca) · tolerável 1:40–2:05 |
| **Trilha** | A (canal aberto) · aquisição |
| **Palavra-chave** | `IFR de Connors` (início do título) |
| **Analogia** | **Termômetro de baixa frequência** — exige alinhamento de três peças para disparar |
| **Prompt base** | `../../estrategia/PROMPT_BASE_NIGHTCAFE.md` |
| **Referência de formato** | `../IND-F3-01-ROE/ROTEIRO.md` (ritual de 5 blocos, D36) |
| **Fonte técnica** | `veredito-api/.../indicadores/tecnicos/rsi.py` (`RsiConnors`, período 3 + streak 2 + rank 100, saída `10`/`90`) |
| **Sessão do canal** | `Reversão e Momento — indicadores técnicos` (planejada — D37) |
| **Personalidade na família** | O **exigente**: sinais raros porque combina três leituras diferentes. |
| **Exemplos (bloco 3/4)** | Bike messenger (C) — funciona; caçamba de entulho de fim de semana (C) — falha — `BANCO_EXEMPLOS_MICRONEGOCIOS.md` |

---

## NOTAS DE EDIÇÃO

Ver `NOTAS_EDICAO.md` nesta pasta.

---

## B1 — GANCHO (0:00 – 0:20)

| Áudio | Vídeo |
|---|---|
| "E se você quisesse um termômetro que quase não apita?" | `overlays/ficha.png` entra por baixo |
| "Aqui está o IFR de Connors." | Lettering `IFR DE CONNORS` |
| "Sinais raros, mas fortes." | **pausa 3 s** |

**Tempo:** 20 s · 2 takes · 20 palavras

---

## B2 — FICHA (0:20 – 0:50)

Vamos dissecar o bicho.

| Áudio | Vídeo |
|---|---|
| "Ficha: IFR (ou RSI) de Connors. Indicador técnico." | `overlays/ficha.png` — nome por cima |
| "Família Osciladores e Momentum. Plano Básico do Veredito Invest." | Lettering `BÁSICO` |
| "Junta três peças: IFR de 3 dias, sequência de alta ou baixa, e rank de 100 pregões." | Infográfico `(IFR 3 + SEQ. 2 + RANK 100) ÷ 3` · **pausa 3 s** |
| "Zonas extremas de 10 e 90. Por isso os sinais são raros." | Lettering `10/90 = ZONA EXTREMA` · **pausa 2 s** |
| "Ele não diz se o negócio é bom." | Lettering `NÃO MEDE O NEGÓCIO` |

**Tempo:** 30 s · 2 takes · 54 palavras

---

## B3 — QUANDO FUNCIONA (0:50 – 1:20)

Quando ele funciona:
- exemplos em linguagem de gente

| Áudio | Vídeo |
|---|---|
| "O bike messenger teve 10 dias seguidos de queda e o volume despencou." | `overlays/sucesso-1.png` |
| "As três peças do Connors alinharam no extremo, marcando 15." | `overlays/sucesso-1.png` · **pausa 2 s** |
| "O sinal raro de sobrevenda disparou, antecipando a retomada por 3 dias." | Setas `15 → SINAL FAVORÁVEL` · **pausa 2 s** |
| "Três peças concordando: o fundo é forte." | Texto `TRÊS PEÇAS = SINAL CONFIÁVEL` |
| "Para o bike messenger, esse fundo raro é a chance." | `overlays/sucesso-1.png` |

**Tempo:** 30 s · 2 takes · 52 palavras

---

## B4 — QUANDO FALHA (1:20 – 1:45)

Quando ele engana.
- o detalhe que estragaria a propaganda:

| Áudio | Vídeo |
|---|---|
| "O caçamba de entulho de fim de semana faz poucos eventos por mês." | `overlays/falha-2.png` |
| "Com atividade esparsa, as três peças do Connors nunca alinham." | `overlays/falha-2.png` · **pausa 2 s** |
| "Sem sequência frequente, o indicador não tem o que ler." | Lettering `POUCOS EVENTOS = SEM SINAL` |
| "O problema é o próprio negócio: eventos raros demais, nunca alinhados." | `overlays/falha-2.png` |
| "Para calcular o ranking, exige no mínimo 101 pregões. Sem histórico, ele não aparece." | Lettering `MÍN. 101 PREGÕES` · **pausa 2 s** |

**Tempo:** 25 s · 2 takes · 58 palavras

---

## B5 — AVISO E FECHO (1:45 – 2:00)

| Áudio | Vídeo |
|---|---|
| — | Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO` · **6 s sem voz** |
| "Sinais de baixa frequência, não alertas diários." | Lettering `BAIXA FREQUÊNCIA` |

**Tempo:** 15 s · 1 take · 7 palavras

---

## Timing

| Bloco | Início | Duração | Palavras | Derivado (120 ppm) | ppm | Tela sem voz |
|---|---|---|---|---|---|---|
| B1 | 0:00 | 0:20 | 20 | 10 s | 120 | 10 s |
| B2 | 0:20 | 0:50 | 54 | 25 s | 130 | 5 s |
| B3 | 0:50 | 1:20 | 52 | 25 s | 125 | 5 s |
| B4 | 1:20 | 1:45 | 58 | 30 s | 116 | −5 s (overflow) |
| B5 | 1:45 | 2:00 | 7 | 5 s | 84 | 10 s |
| | **Total** | **2:00** | **191** | **~95 s fala** | **~120 ppm** | **~25 s** |

---

## Texto corrido para decorar

E se um termômetro disparasse sinais demais e você quisesse um que quase não apita? Essa é a ideia por trás do IFR de Connors.

Ficha: IFR (ou RSI) de Connors. Indicador técnico. Família Osciladores e Momentum. Plano Básico do Veredito Invest. Ele junta três peças: IFR de 3 dias, sequência de alta ou baixa, e rank dos últimos 100 pregões. Usa zonas extremas de 10 e 90. Por isso, os sinais são bem mais raros. Ele não diz se o negócio é bom.

**QUANDO FUNCIONA:**
O bike messenger teve 10 dias seguidos de queda e o volume despencou. As três peças do Connors alinharam no extremo, marcando 15. O sinal raro de sobrevenda disparou, antecipando a retomada por 3 dias. Quando as três peças concordam, o fundo é forte. Para o bike messenger, esse fundo raro é a chance.

**QUANDO FALHA:**
O caçamba de entulho de fim de semana faz poucos eventos por mês. Com atividade esparsa, as três peças do Connors nunca alinham. Sem sequência frequente, o indicador não tem o que ler. O problema é o próprio negócio: eventos raros demais, nunca alinhados. Para calcular o ranking, exige no mínimo 101 pregões. Sem histórico, ele não aparece.

Connors é para quem quer sinais de baixa frequência, não alertas diários.

---


## IMAGENS — MANIFESTO

| Imagem | Arquivo | Descrição |
|---|---|---|
| Ficha | overlays/ficha.png | Tabela campo/valor 2-col, transparente, com balança e velas |
## Metadados (YouTube)

**Palavra-chave:** `IFR de Connors` (início do título)

**Título (58 car.):** `IFR de Connors: sinais tão raros que quase não aparecem`

**Thumbnail:** `10/90 = EXTREMO` (15 car.) · layout da família Osciladores e Momentum · arquivo: `thumbnail.png` (1008×1792, gerada pela skill)

**Descrição:**

```
O IFR de Connors combina 3 medidas em uma só média: IFR de 3 dias, sequência de altas/baixas (2 dias), e posição do retorno nos últimos 100 pregões. 

Funciona bem quando: reversões profundas são raras e vale a pena esperar (bike messenger com 10 dias de baixa)
Falha quando: o negócio tem poucos eventos (caçamba de entulho) ou histórico curto de 101 pregões impede o cálculo

00:00 A pergunta
00:15 Ficha e as 3 peças
00:45 Quando funciona: 10 dias de baixa
01:15 Quando falha: poucos eventos
01:45 Educação · Não recomendação

Conteúdo educacional. Não sou analista CNPI e não faço recomendação de compra ou venda. O Veredito Invest é uma calculadora de indicadores técnicos e fundamentalistas de mercado — não constitui recomendação de investimento nem aconselhamento financeiro. Os exemplos são ilustrativos para ensinar: não são projeção nem simulação para o seu caso.

Assista na sessão Reversão e Momento: [link da playlist]

#IFRConnors #IFR #RSI #indicadorestecnicos #educacaofinanceira
```
