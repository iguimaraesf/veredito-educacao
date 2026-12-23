# ROTEIRO — IND-T2-04 · IFR de Connors

| Campo | Valor |
|---|---|
| **Série** | Série dos Indicadores Técnicos · família **Osciladores e Momentum** (T2) |
| **Formato** | **2:00** (feed vertical / busca) · tolerável 1:40–2:05 |
| **Trilha** | A (canal aberto) · aquisição |
| **Palavra-chave** | `IFR de Connors` (início do título) |
| **Analogia** | **Termômetro triple** — 3 medidas juntas: preço, sequência de altas/baixas, ranking histórico |
| **Prompt base** | `../../estrategia/PROMPT_BASE_NIGHTCAFE.md` |
| **Referência de formato** | `../IND-F3-01-ROE/ROTEIRO.md` (ritual de 5 blocos, D36) |
| **Fonte técnica** | `veredito-api/.../indicadores/tecnicos/rsi.py` (`RsiConnors`, `rsi_periodo=3`, `streak_periodo=2`, `rank_periodo=100`, saída `10`/`90`) |
| **Sessão do canal** | `Reversão e Momento — indicadores técnicos` (planejada — D37) |
| **Personalidade na família** | O **extremo** que combina 3 componentes para sinais bem raros e precisos. |
| **Exemplos (bloco 3/4)** | Bike messenger (C) · revendedor de móveis usados (A) · caçamba de entulho de fim de semana (C, poucos eventos) — `BANCO_EXEMPLOS_MICRONEGOCIOS.md` |

---

## NOTAS DE EDIÇÃO

Ver `NOTAS_EDICAO.md` nesta pasta.

---

## B1 — GANCHO (0:00 – 0:15)

| Áudio | Vídeo |
|---|---|
| "E se um termômetro disparasse sinais demais? Existe um que quase não dispara?" | `overlays/ficha.png` entra por baixo |
| "Essa é a ideia por trás do IFR de Connors." | Lettering `IFR DE CONNORS` · **pausa 3 s** |

**Tempo:** 15 s · 2 takes · 19 palavras

---

## B2 — FICHA (0:15 – 0:45)

Vamos dissecar o bicho.

| Áudio | Vídeo |
|---|---|
| "Ficha: IFR (ou RSI) de Connors. Indicador técnico." | `overlays/ficha.png` — nome por cima |
| "Família Osciladores e Momentum. Plano Básico do Veredito Invest." | Lettering `BÁSICO` |
| "Ele tira a média de três peças: IFR curto (3 dias), sequência de dias seguidos de alta/baixa (2 dias), e posição do retorno hoje nos últimos 100 pregões." | Infográfico `(IFR 3 + SEQ. 2 + RANK 100) ÷ 3` · **pausa 3 s** |
| "Usa zonas extremas: 10 e 90. Sinais são bem mais raros." | Lettering `10/90 = ZONA EXTREMA` · **pausa 2 s** |
| "Ele não diz se o negócio é bom." | Lettering `NÃO MEDE O NEGÓCIO` |

**Tempo:** 30 s · 2 takes · 48 palavras

---

## B3 — QUANDO FUNCIONA (0:45 – 1:15)

Quando ele funciona:
- exemplos em linguagem de gente

| Áudio | Vídeo |
|---|---|
| "O bike messenger teve 10 dias seguidos de queda. As três peças do Connors alinharam no extremo: IFR curto, sequência de baixa e retorno entre os piores dos 100 pregões." | Gráfico com três linhas |
| "A média das três: 15. Sinal favorável. Ele viu a virada e voltou a subir por 3 dias." | Seta `15 → SINAL FAVORÁVEL` · **pausa 3 s** |
| "No revendedor de móveis usados, o sinal raro apareceu numa queda profunda: recomprou estoque barato ali." | Marca no ranking `PIORES 100 PREGÕES` · **pausa 2 s** |

**Tempo:** 30 s · 2 takes · 42 palavras

---

## B4 — QUANDO FALHA (1:15 – 1:45)

Quando ele engana.
- o detalhe que estragaria a propaganda:

| Áudio | Vídeo |
|---|---|
| "O bike messenger quebrou a corrente em um dia e não rodou. Connors não deu sinal: um dia isolado não mexe o ranking de 100 pregões." | Gráfico plano em 30 |
| "O caçamba de entulho de fim de semana faz poucos eventos por mês: não existe sequência frequente para o indicador ler." | Gráfico com atividade esparsa · `POUCOS EVENTOS` |
| "Em 150 pregões, o depósito de gás e água subiu até 95 e ficou lá. Precisaria voltar para 88 para novo sinal." | Linha alta |
| "Para calcular o ranking, precisa de 101 pregões mínimos. Sem histórico, o indicador não aparece." | Lettering `MÍN. 101 PREGÕES (100 + 1)` · **pausa 2 s** |

**Tempo:** 30 s · 2 takes · 45 palavras

---

## B5 — AVISO E FECHO (1:45 – 2:00)

| Áudio | Vídeo |
|---|---|
| — | Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO` · **6 s sem voz** |
| "Connors é para quem quer sinais de baixa frequência, não de quem precisa de alertas diários." | Lettering `BAIXA FREQUÊNCIA` |

**Tempo:** 15 s · 1 take · 7 palavras

---

## Timing

| Bloco | Início | Duração | Palavras | Derivado (120 ppm) | ppm | Tela sem voz |
|---|---|---|---|---|---|---|
| B1 | 0:00 | 0:15 | 19 | 10 s | 114 | 3 s |
| B2 | 0:15 | 0:30 | 48 | 25 s | 115 | 7 s |
| B3 | 0:45 | 0:30 | 42 | 20 s | 126 | 8 s |
| B4 | 1:15 | 0:30 | 45 | 20 s | 135 | 7 s |
| B5 | 1:45 | 0:15 | 7 | 5 s | 84 | 6 s |
| | **Total** | **2:00** | **161** | **~78 s fala** | **~78 ppm** | **~31 s** |

---

## Texto corrido para decorar

E se um termômetro disparasse sinais demais? Existe um que quase não dispara? Essa é a ideia por trás do IFR de Connors.

Ficha: IFR (ou RSI) de Connors. Indicador técnico. Família Osciladores e Momentum. Plano Básico do Veredito Invest. Ele tira a média de três peças: IFR curto (3 dias), sequência de dias seguidos de alta/baixa (2 dias), e posição do retorno hoje nos últimos 100 pregões. Usa zonas extremas: 10 e 90. Sinais são bem mais raros. Ele não diz se o negócio é bom.

**QUANDO FUNCIONA:**
O bike messenger teve 10 dias seguidos de queda no volume de entregas. IFR de 3 dias mostrava 28, a sequência mostrava 'baixa', e o ranking mostrava 'retorno negativo'. A média dos três: 15. Sinal favorável saiu. Ele viu a virada e teve 3 dias seguidos de alta. No revendedor de móveis usados, o retorno do mês caiu até ficar entre os piores dos últimos 100 pregões. O sinal raro apareceu. Foi ali que ele recomprou estoque barato. Em 101 pregões, o índice saiu de 88 para 92.

**QUANDO FALHA:**
O bike messenger quebrou a corrente em um dia e não rodou. O índice não deu sinal. Um dia parado não mexe o ranking de 100 pregões. Connors pesa mais nessa janela. O caçamba de entulho de fim de semana faz poucos eventos por mês: não existe sequência frequente para o Connors ler. Em 150 pregões, o depósito de gás e água do bairro subiu até o índice 95. Precisaria voltar para 88 para novo sinal (ou 10 para saída). Para calcular o ranking, precisa de 101 pregões mínimos. Sinais são tão raros que um único dia bom pode virar sinal de entrada e saída no mesmo dia.

Connors é para quem quer sinais de baixa frequência, não de quem precisa de alertas diários.

---


## IMAGENS — MANIFESTO

| Imagem | Arquivo | Descrição |
|---|---|---|
| Ficha | overlays/ficha.png | Tabela campo/valor 2-col, transparente, com balança e velas |
## Metadados (YouTube)

**Palavra-chave:** `IFR de Connors` (início do título)

**Título (58 car.):** `IFR de Connors: sinais tão raros que quase não aparecem`

**Thumbnail:** `10/90 = EXTREMO` (15 car.) · layout da família Osciladores e Momentum

**Descrição:**

```
O IFR de Connors combina 3 medidas em uma só média: IFR de 3 dias, sequência de altas/baixas (2 dias), e posição do retorno nos últimos 100 pregões. 

Funciona bem quando: reversões profundas são raras e valer a pena esperar (bike messenger com 10 dias de baixa, revendedor de móveis recomprando estoque barato)
Falha quando: o negócio tem poucos eventos (caçamba de entulho) ou um dia isolado não mexe o ranking de 100 pregões

00:00 A pergunta
00:15 Ficha e as 3 peças
00:45 Quando funciona: 10 dias de baixa
01:15 Quando falha: evento isolado
01:45 Educação · Não recomendação

Conteúdo educacional. Não sou analista CNPI e não faço recomendação de compra ou venda. O Veredito Invest é uma calculadora de indicadores técnicos e fundamentalistas de mercado — não constitui recomendação de investimento nem aconselhamento financeiro. Os exemplos são ilustrativos para ensinar: não são projeção nem simulação para o seu caso.

Assista na sessão Reversão e Momento: [link da playlist]

#IFRConnors #IFR #RSI #indicadorestecnicos #educacaofinanceira
```
