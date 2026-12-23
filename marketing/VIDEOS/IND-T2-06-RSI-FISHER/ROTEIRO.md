# ROTEIRO — IND-T2-06 · Transformada de Fisher

| Campo | Valor |
|---|---|
| **Série** | Série dos Indicadores Técnicos · família **Osciladores e Momentum** (T2) |
| **Formato** | **2:00** (feed vertical / busca) · tolerável 1:40–2:05 |
| **Trilha** | A (canal aberto) · aquisição |
| **Palavra-chave** | `Transformada de Fisher` (início do título) |
| **Analogia** | **Lupa nos extremos** — destaca cada vale/pico local para capturar viradas rápidas |
| **Prompt base** | `../../estrategia/PROMPT_BASE_NIGHTCAFE.md` |
| **Referência de formato** | `../IND-F3-01-ROE/ROTEIRO.md` (ritual de 5 blocos, D36) |
| **Fonte técnica** | `veredito-api/.../indicadores/tecnicos/rsi.py` (`RsiFisher`, `periodo=9`, `periodo_sinal=1`, cruzamento com a própria linha defasada) |
| **Sessão do canal** | `Reversão e Momento — indicadores técnicos` (planejada — D37) |
| **Personalidade na família** | O **detetista de viradas** — identifica cada mudança, mas pode gerar ruído. |
| **Exemplos (bloco 3/4)** | Passeador de cachorro (D) · kit festa "pegue e monte" alugado (E, sazonal) — `BANCO_EXEMPLOS_MICRONEGOCIOS.md` |

---

## NOTAS DE EDIÇÃO

Ver `NOTAS_EDICAO.md` nesta pasta.

---

## B1 — GANCHO (0:00 – 0:15)

| Áudio | Vídeo |
|---|---|
| "E se um indicador não usasse 30 nem 70, só destacasse cada virada?" | `overlays/ficha.png` entra por baixo |
| "Essa é a Transformada de Fisher." | Lettering `FISHER · PONTOS DE INFLEXÃO` · **pausa 3 s** |

**Tempo:** 15 s · 2 takes · 19 palavras

---

## B2 — FICHA (0:15 – 0:45)

Desmontando o brinquedo para ver as engrenagens.

| Áudio | Vídeo |
|---|---|
| "Ficha: Transformada de Fisher. Indicador técnico." | `overlays/ficha.png` — nome por cima |
| "Família Osciladores e Momentum. Plano Básico do Veredito Invest." | Lettering `BÁSICO` |
| "É um IFR (ou RSI) esticado: olha o ponto médio dos últimos 9 pregões e estira os extremos." | Infográfico `0,5 × ln((1 + v) ÷ (1 − v)) · 9 PREGÕES` · **pausa 3 s** |
| "Não tem teto fixo: costuma oscilar entre -4 e +4." | Eixo vertical `-4` a `+4` (sem faixas fixas) · **pausa 3 s** |
| "Ele não diz se o negócio é bom." | Lettering `NÃO MEDE O NEGÓCIO` |

**Tempo:** 30 s · 2 takes · 48 palavras

---

## B3 — QUANDO FUNCIONA (0:45 – 1:15)

Quando ele funciona:
- exemplos do dia a dia

| Áudio | Vídeo |
|---|---|
| "O passeador de cachorro viu a agenda virar de repente: 2 dias vazios, 3 cheios." | Gráfico de agenda → curva oscilante |
| "Fisher detectou a primeira inflexão no dia 2 — antes de qualquer média reagir." | Gráfico comparando Fisher vs Clássico · **pausa 2 s** |
| "No dia seguinte, confirmou com o cruzamento da linha defasada." | Setas mostrando confirmação · **pausa 2 s** |
| "É o indicador de quem vive o dia a dia do negócio: cada virada curta importa." | Texto `VIRADA CURTA = SINAL` |

**Tempo:** 30 s · 2 takes · 39 palavras

---

## B4 — QUANDO FALHA (1:15 – 1:45)

Quando ele engana.
- a letra miúda que ninguém lê:

| Áudio | Vídeo |
|---|---|
| "O locador de kit festa teve reserva de aniversário num sábado. Fisher apontou virada no dia seguinte." | Gráfico com pico |
| "Mas era uma data conhecida, não tendência. Sinal foi falso." | Lettering `PICO ≠ MUDANÇA` |
| "Em movimento lateral, gera sinal a cada 1-2 dias." | Gráfico subindo e descendo constantemente |
| "Nem toda inflexão perto de zero é mudança de rumo." | Lettering `RUÍDO = SINAIS FALSOS` |
| "Para calcular, precisa de janela suficiente:" | Lettering `MÍN. 21 PREGÕES (9 + 1 sinal + 1)` |
| "Sem histórico, o indicador não aparece." | Lettering `SEM HISTÓRICO → SEM SINAL` |

**Tempo:** 30 s · 2 takes · 44 palavras

---

## B5 — AVISO E FECHO (1:45 – 2:00)

| Áudio | Vídeo |
|---|---|
| — | Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO` · **6 s sem voz** |
| "Fisher é para quem quer cada detalhe. Mas fique atento ao barulho." | Lettering `DETALHE = RUÍDO` |

**Tempo:** 15 s · 1 take · 7 palavras

---

## Timing

| Bloco | Início | Duração | Palavras | Derivado (120 ppm) | ppm | Tela sem voz |
|---|---|---|---|---|---|---|
| B1 | 0:00 | 0:15 | 19 | 10 s | 114 | 3 s |
| B2 | 0:15 | 0:30 | 48 | 25 s | 115 | 7 s |
| B3 | 0:45 | 0:30 | 39 | 20 s | 117 | 8 s |
| B4 | 1:15 | 0:30 | 44 | 20 s | 132 | 7 s |
| B5 | 1:45 | 0:15 | 7 | 5 s | 84 | 6 s |
| | **Total** | **2:00** | **157** | **~78 s fala** | **~78 ppm** | **~31 s** |

---

## Texto corrido para decorar

E se um indicador não usasse 30 nem 70, só destacasse cada virada? Essa é a Transformada de Fisher.

Ficha: Transformada de Fisher. Indicador técnico. Família Osciladores e Momentum. Plano Básico do Veredito Invest. É um IFR (ou RSI) esticado: olha o ponto médio dos últimos 9 pregões e estira os extremos. Não tem teto fixo: costuma oscilar entre -4 e +4. Ele não diz se o negócio é bom.

**QUANDO FUNCIONA:**
O passeador de cachorro viu a agenda virar de repente: 2 dias vazios, 3 cheios. Fisher detectou a primeira inflexão no dia 2 — antes de qualquer média reagir. No dia seguinte, confirmou com o cruzamento da linha defasada. É o indicador de quem vive o dia a dia do negócio: cada virada curta importa.

**QUANDO FALHA:**
O locador de kit festa teve reserva de aniversário num sábado. Fisher apontou virada no dia seguinte. Mas era uma data conhecida, não tendência. Sinal foi falso. Em movimento lateral, gera sinal a cada 1-2 dias. Nem toda inflexão perto de zero é mudança de rumo. Para calcular, precisa de janela suficiente: 21 pregões (9 + 1 sinal + 1). Sem histórico, o indicador não aparece.

Fisher é para quem quer cada detalhe. Mas fique atento ao barulho.

---


## IMAGENS — MANIFESTO

| Imagem | Arquivo | Descrição |
|---|---|---|
| Ficha | overlays/ficha.png | Tabela campo/valor 2-col, transparente, com balança e velas |
## Metadados (YouTube)

**Palavra-chave:** `Transformada de Fisher` (início do título)

**Título (58 car.):** `Transformada de Fisher: cada virada que importa`

**Thumbnail:** `RUÍDO = DETALHE` (18 car.) · layout da família Osciladores e Momentum

**Descrição:**

```
A Transformada de Fisher destaca cada vale/pico local para capturar viradas rápidas — mas sem teto fixo, exige confirmação e gera ruído em movimento lateral.

Funciona bem quando: viradas curtas importam no dia a dia (passeador com agenda virando de repente)
Falha quando: data sazonal conhecida ou movimento lateral geram sinais falsos (reserva de aniversário, lateralidade)

00:00 A pergunta
00:15 Ficha e escala sem teto
00:45 Vale e pico local
01:15 Ruído perto de zero
01:45 Educação · Não recomendação

Conteúdo educacional. Não sou analista CNPI e não faço recomendação de compra ou venda. O Veredito Invest é uma calculadora de indicadores técnicos e fundamentalistas de mercado — não constitui recomendação de investimento nem aconselhamento financeiro. Os exemplos são ilustrativos para ensinar: não são projeção nem simulação para o seu caso.

Assista na sessão Reversão e Momento: [link da playlist]

#TransformadaDeFisher #FisherTransform #IFR #RSI #indicadorestecnicos #educacaofinanceira
```
