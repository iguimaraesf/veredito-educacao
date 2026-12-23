# ROTEIRO — IND-T2-07 · QQE (Qualificador Quantitativo Estocástico)

| Campo | Valor |
|---|---|
| **Série** | Série dos Indicadores Técnicos · família **Osciladores e Momentum** (T2) |
| **Formato** | **2:00** (feed vertical / busca) · tolerável 1:40–2:05 |
| **Trilha** | A (canal aberto) · aquisição |
| **Palavra-chave** | `QQE` (início do título) |
| **Analogia** | **Termômetro de regime** — segue a tendência, não o impulso |
| **Prompt base** | `../../estrategia/PROMPT_BASE_NIGHTCAFE.md` |
| **Referência de formato** | `../IND-F3-01-ROE/ROTEIRO.md` (ritual de 5 blocos, D36) |
| **Fonte técnica** | `veredito-api/.../indicadores/tecnicos/rsi.py` (`RsiQqe`, `periodo=14`, `suavizacao=5`, `fator=4.236`, virada de `QQEd` `-1/+1`) |
| **Sessão do canal** | `Reversão e Momento — indicadores técnicos` (planejada — D37) |
| **Diferença na família** | **Não** é oscilador de repique (como Clássico, Cutler, Estocástico, Connors e Laguerre): é indicador de **regime / tendência de médio prazo**. Usa RSI suavizado com bandas móveis; sinais são bem mais raros. |
| **Exemplos (bloco 3/4)** | Van escolar com rota fixa (C, contrato mensal) · piscina de bolinha e cama elástica alugadas (E, temporada longa) — `BANCO_EXEMPLOS_MICRONEGOCIOS.md` |

---

## NOTAS DE EDIÇÃO

Ver `NOTAS_EDICAO.md` nesta pasta.

---

## B1 — GANCHO (0:00 – 0:15)

| Áudio | Vídeo |
|---|---|
| "E se, em vez de caçar repique, o termômetro de fôlego seguisse a tendência?" | `overlays/ficha.png` entra por baixo |
| "Essa é a ideia do QQE." | Lettering `QQE · INDICADOR DE TENDÊNCIA` · **pausa 3 s** |

**Tempo:** 15 s · 2 takes · 19 palavras

---

## B2 — FICHA (0:15 – 0:45)

Puxa a capivara pra fora desse mato.

| Áudio | Vídeo |
|---|---|
| "Ficha: QQE. Indicador técnico." | `overlays/ficha.png` — nome por cima |
| "Família Osciladores e Momentum. Plano Completo do Veredito Invest." | Lettering `COMPLETO` |
| "É um IFR (ou RSI) suavizado: pega o índice de 14 pregões, suaviza por 5 e cria bandas móveis em volta." | Infográfico `IFR 14 → EMA 5 → BANDAS (× 4,236)` · **pausa 3 s** |
| "Quando ele rompe a banda de cima: regime vira favorável." | Setas mostrando rompimento de faixa · lettering `VIRADA DE QQEd: −1 / +1` |
| "Ele não diz se o negócio é bom." | Lettering `NÃO MEDE O NEGÓCIO` |

**Tempo:** 30 s · 2 takes · 48 palavras

---

## B3 — QUANDO FUNCIONA (0:45 – 1:15)

Quando ele funciona:
- exemplos sem maquiagem

| Áudio | Vídeo |
|---|---|
| "A van escolar tem contrato fixo: 3 semanas de volta às aulas, agenda cheia." | Gráfico de agenda subindo em degraus |
| "Clássico dava sinais de repique no caminho. QQE confirmou o regime só no dia 12 — e o sinal aguentou até o fim do semestre." | Gráfico comparando repiques vs linha de regime · **pausa 3 s** |
| "Na locadora de piscina de bolinha, a temporada de verão foi confirmada por rompimento de banda: tendência de médio prazo." | Setas mostrando confirmação de tendência · **pausa 2 s** |
| "Em negócios com tendência clara de meses, QQE é o termômetro mais sólido." | Texto `TENDÊNCIA CLARA = SINAL CONFIÁVEL` |

**Tempo:** 30 s · 2 takes · 42 palavras

---

## B4 — QUANDO FALHA (1:15 – 1:45)

Quando ele engana.
- o que o relatório corta na última página:

| Áudio | Vídeo |
|---|---|
| "A van escolar furou um pneu em um dia e não rodou. QQE não deu sinal." | Gráfico plano em 30 |
| "Porque o evento isolado não mexe a tendência de meses. QQE é de médio prazo." | Lettering `EVENTO ISOLADO ≠ TENDÊNCIA` |
| "Em movimento lateral, sinal vem apenas em rompimento de banda." | Linha oscilando dentro das bandas |
| "Em movimentos curtos e rápidos, perde o começo da perna." | Gráfico com queda rápida sem sinal |
| "Para calcular, precisa de janela suficiente:" | Lettering `MÍN. 71 PREGÕES (5×14+1)` |
| "Sem histórico, o indicador não aparece." | Lettering `SEM HISTÓRICO → SEM SINAL` |

**Tempo:** 30 s · 2 takes · 46 palavras

---

## B5 — AVISO E FECHO (1:45 – 2:00)

| Áudio | Vídeo |
|---|---|
| — | Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO` · **6 s sem voz** |
| "QQE é para quem quer confiança, não velocidade." | Lettering `CONFIANÇA > VELOCIDADE` |

**Tempo:** 15 s · 1 take · 7 palavras

---

## Timing

| Bloco | Início | Duração | Palavras | Derivado (120 ppm) | ppm | Tela sem voz |
|---|---|---|---|---|---|---|
| B1 | 0:00 | 0:15 | 19 | 10 s | 114 | 3 s |
| B2 | 0:15 | 0:30 | 48 | 25 s | 115 | 7 s |
| B3 | 0:45 | 0:30 | 42 | 20 s | 126 | 8 s |
| B4 | 1:15 | 0:30 | 46 | 20 s | 138 | 7 s |
| B5 | 1:45 | 0:15 | 7 | 5 s | 84 | 6 s |
| | **Total** | **2:00** | **162** | **~78 s fala** | **~78 ppm** | **~31 s** |

---

## Texto corrido para decorar

E se, em vez de caçar repique, o termômetro de fôlego seguisse a tendência? Essa é a ideia do QQE.

Ficha: QQE. Indicador técnico. Família Osciladores e Momentum. Plano Completo do Veredito Invest. É um IFR (ou RSI) suavizado: pega o índice de 14 pregões, suaviza por 5 e cria bandas móveis em volta. Quando ele rompe a banda de cima: regime vira favorável. Ele não diz se o negócio é bom.

**QUANDO FUNCIONA:**
A van escolar tem contrato fixo: 3 semanas de volta às aulas, agenda cheia. Clássico dava sinais de repique no caminho. QQE confirmou o regime só no dia 12 — e o sinal aguentou até o fim do semestre. Na locadora de piscina de bolinha, a temporada de verão foi confirmada por rompimento de banda: tendência de médio prazo. Em negócios com tendência clara de meses, QQE é o termômetro mais sólido.

**QUANDO FALHA:**
A van escolar furou um pneu em um dia e não rodou. QQE não deu sinal. Porque o evento isolado não mexe a tendência de meses. QQE é de médio prazo. Em movimento lateral, sinal vem apenas em rompimento de banda. Em movimentos curtos e rápidos, perde o começo da perna. Para calcular, precisa de janela suficiente: 71 pregões (5×14+1). Sem histórico, o indicador não aparece.

QQE é para quem quer confiança, não velocidade.

---


## IMAGENS — MANIFESTO

| Imagem | Arquivo | Descrição |
|---|---|---|
| Ficha | overlays/ficha.png | Tabela campo/valor 2-col, transparente, com balança e velas |
## Metadados (YouTube)

**Palavra-chave:** `QQE` (início do título)

**Título (58 car.):** `QQE: o IFR suavizado que segue a tendência`

**Thumbnail:** `TENDÊNCIA > IMPULSO` (18 car.) · layout da família Osciladores e Momentum

**Descrição:**

```
O QQE (Qualificador Quantitativo Estocástico) é diferente de todos os outros IFRs: em vez de caçar repique, ele segue a tendência de médio prazo. Pega o IFR (RSI) de 14 pregões, suaviza e cria bandas móveis — o regime só vira quando a banda é rompida.

Funciona bem quando: tendências claras de médio prazo e o espectador quer confiança em vez de velocidade (van escolar com contrato fixo, locadora confirmando temporada de verão)
Falha quando: evento isolado de um dia, movimento lateral ou histórico curto (pneu furado, fakeout rápido)

00:00 A pergunta
00:15 Ficha e bandas móveis
00:45 Regime confirmou até o fim do semestre
01:15 Quando falha: evento isolado
01:45 Educação · Não recomendação

Conteúdo educacional. Não sou analista CNPI e não faço recomendação de compra ou venda. O Veredito Invest é uma calculadora de indicadores técnicos e fundamentalistas de mercado — não constitui recomendação de investimento nem aconselhamento financeiro. Os exemplos são ilustrativos para ensinar: não são projeção nem simulação para o seu caso.

Assista na sessão Reversão e Momento: [link da playlist]

#QQE #IFR #RSI #indicadorestecnicos #educacaofinanceira
```
