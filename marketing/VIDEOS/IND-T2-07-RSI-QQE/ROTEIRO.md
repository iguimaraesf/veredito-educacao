# ROTEIRO — IND-T2-07 · IFR de QQE

| Campo | Valor |
|---|---|
| **Série** | Série dos Indicadores Técnicos · família **Osciladores e Momentum** (T2) |
| **Formato** | **2:00** (feed vertical / busca) · tolerável 1:40–2:05 |
| **Trilha** | A (canal aberto) · aquisição |
| **Palavra-chave** | `IFR de QQE` (início do título) |
| **Analogia** | **Sinal em regime** — identifica quando o mercado muda de patamar |
| **Prompt base** | `../../estrategia/PROMPT_BASE_NIGHTCAFE.md` |
| **Referência de formato** | `../IND-F3-01-ROE/ROTEIRO.md` (ritual de 5 blocos, D36) |
| **Fonte técnica** | `veredito-api/.../indicadores/tecnicos/rsi.py` (`RsiQQE`, fase avançada, escala 0–100, saída `30`/`70`) |
| **Sessão do canal** | `Reversão e Momento — indicadores técnicos` (planejada — D37) |
| **Personalidade na família** | O **estratégico**: apenas reage quando o regime confirma |
| **Exemplos (bloco 3/4)** | Van escolar (D) — funciona; pneu furado (D) — falha — `BANCO_EXEMPLOS_MICRONEGOCIOS.md` |

## NOTAS DE EDIÇÃO

Ver `NOTAS_EDICAO.md` nesta pasta.

## B1 — GANCHO (0:00 – 0:15)

| Áudio | Vídeo |
|---|---|
| "E se o indicador só desse sinal quando o mercado muda de patamar?" | `overlays/ficha.png` entra por baixo |
| "Essa é a lógica do QQE." | Lettering `QQE · REGIME CONFIRMADO` · **pausa 3 s** |

**Tempo:** 15 s · 2 takes · 19 palavras

## B2 — FICHA (0:15 – 0:45)

Vamos entender os regimes.

| Áudio | Vídeo |
|---|---|
| "Ficha: Índice de força relativa - IFR (ou RSI) de QQE. Indicador técnico." | `overlays/ficha.png` — nome por cima |
| "Família Osciladores e Momentum. Plano COMPLETO do Veredito Invest." | Lettering `COMPLETO` |
| "Ele usa fases avançadas pra confirmar tendência." | Infográfico `QQE: fase 1 → fase 2 → fase 3` · **pausa 3 s** |
| "Saída em 30 e 70, como o IFR clássico." | Lettering `0–100 · 30/70` · **pausa 2 s** |
| "Só apita quando o regime muda de patamar." | Lettering `REGIME ≠ VARIAÇÃO` · **pausa 2 s** |
| "Ele não diz se o negócio é bom." | Lettering `NÃO MEDE O NEGÓCIO` |

**Tempo:** 30 s · 2 takes · 54 palavras

## B3 — QUANDO FUNCIONA (0:45 – 1:15)

Quando ele funciona:
- exemplos confirmados

| Áudio | Vídeo |
|---|---|
| "Van escolar muda de regime no dia 12: passou de lateral para tendência de queda." | `overlays/sucesso-1.png` |
| "QQE confirmou regime no dia 12, antes do Clássico reagir." | `overlays/sucesso-1.png` · **pausa 2 s** |
| "A mudança de fase trouxe o sinal: direção confirmada." | `escala-rsi.png` · lettering `REGIME MUDANÇA = SINAL` · **pausa 2 s** |
| "Para a rotina escolar, saber antes é planejar a semana." | Texto `REGIME CONFIRMADO = SINAL CEDO` |
| "O sinal confirmado vale mais que a variação diária." | `overlays/sucesso-1.png` |
| "Regime cedo melhora o planejamento da rotina semanal." | `overlays/sucesso-1.png` |

**Tempo:** 30 s · 2 takes · 61 palavras

## B4 — QUANDO FALHA (1:15 – 1:45)

Quando ele engana.
- o evento que parece mudança mas isola:

| Áudio | Vídeo |
|---|---|
| "Num outro dia, o motorista da van furou um pneu: um dia parado, nada de demanda nova." | `overlays/falha-1.png` |
| "QQE não deu sinal: o evento não mudou o regime." | `overlays/falha-1.png` · **pausa 2 s** |
| "Pneu furado parece mudança, mas é só evento pontual." | Lettering `EVENTO ISOLADO ≠ TENDÊNCIA` |
| "Sem 71 pregões de histórico, ele nem aparece." | Lettering `MÍN. 71 PREGÕES` · **pausa 2 s** |

**Tempo:** 30 s · 2 takes · 44 palavras

## B5 — AVISO E FECHO (1:45 – 2:00)

| Áudio | Vídeo |
|---|---|
| — | Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO` · **6 s sem voz** |
| "QQE só sinaliza quando o regime confirma. Pneu furado não é mudança." | Lettering `REGIME ≠ EVENTO ISOLADO` |

**Tempo:** 15 s · 1 take · 12 palavras

## Timing

| Bloco | Início | Duração | Palavras | Derivado (120 ppm) | ppm | Tela sem voz |
|---|---|---|---|---|---|---|
| B1 | 0:00 | 0:15 | 19 | 10 s | 114 | 5 s |
| B2 | 0:15 | 0:30 | 54 | 25 s | 130 | 5 s |
| B3 | 0:45 | 0:30 | 61 | 30 s | 122 | 0 s |
| B4 | 1:15 | 0:30 | 44 | 20 s | 132 | 10 s |
| B5 | 1:45 | 0:15 | 12 | 5 s | 144 | 10 s |
| | **Total** | **2:00** | **190** | **~90 s fala** | **~127 ppm** | **~30 s** |

## Texto corrido para decorar

E se o indicador só desse sinal quando o mercado muda de patamar? Essa é a lógica do QQE.

Ficha: IFR (ou RSI) de QQE. Indicador técnico. Família Osciladores e Momentum. Plano COMPLETO do Veredito Invest. Ele usa fases avançadas pra confirmar tendência. Saída em 30 e 70, como o IFR clássico. Só apita quando o regime muda de patamar. Ele não diz se o negócio é bom.

**QUANDO FUNCIONA:**
Van escolar muda de regime no dia 12: passou de lateral para tendência de queda. QQE confirmou regime no dia 12, antes do Clássico reagir. A mudança de fase trouxe o sinal: direção confirmada. Para a rotina escolar, saber antes é planejar a semana.

**QUANDO FALHA:**
Num outro dia, o motorista da van furou um pneu: um dia parado, nada de demanda nova. QQE não deu sinal: o evento não mudou o regime. Pneu furado parece mudança, mas é só evento pontual. Sem 71 pregões de histórico, ele nem aparece.

QQE só sinaliza quando o regime confirma. Pneu furado não é mudança.

## IMAGENS — MANIFESTO

| Imagem | Arquivo | Descrição |
|---|---|---|
| Ficha | overlays/ficha.png | Tabela campo/valor 2-col, transparente, com balança e velas |

## Metadados (YouTube)

**Palavra-chave:** `IFR de QQE` (início do título)

**Título (58 car.):** `IFR de QQE: o indicador que espera o regime confirmar`

**Thumbnail:** `REGIME CONFIRMADO` (23 car.) · layout da família Osciladores e Momentum · arquivo: `thumbnail.png` (1008×1792, gerada pela skill)

**Descrição:**

```
O IFR de QQE usa fases avançadas para confirmar tendência antes de gerar sinal — filtra eventos isolados que não representam mudança de regime.

Funciona bem quando: mudança de regime é confirmada (van escolar com fase confirmada no dia 12)
Falha quando: evento isolado parece mudança (pneu furado em um dia, QQE ignora)

00:00 A pergunta
00:15 Ficha e fases avançadas
00:45 Regime vs evento
01:15 Confermação
01:45 Educação · Não recomendação

Conteúdo educacional. Não sou analista CNPI e não faço recomendação de compra ou venda. O Veredito Invest é uma calculadora de indicadores técnicos e fundamentalistas de mercado — não constitui recomendação de investimento nem aconselhamento financeiro. Os exemplos são ilustrativos para ensinar: não são projeção nem simulação para o seu caso.

Assista na sessão Reversão e Momento: [link da playlist]

#IFRQQE #QQE #RSI #indicadorestecnicos #educacaofinanceira
```