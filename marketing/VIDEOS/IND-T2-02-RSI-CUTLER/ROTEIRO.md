# ROTEIRO — IND-T2-02 · IFR de Cutler

| Campo | Valor |
|---|---|
| **Série** | Série dos Indicadores Técnicos · família **Osciladores e Momentum** (T2) |
| **Formato** | **2:00** (feed vertical / busca) · tolerável 1:40–2:05 |
| **Trilha** | A (canal aberto) · aquisição |
| **Palavra-chave** | `IFR de Cutler` (início do título) |
| **Analogia** | **Memória curta que esquece o passado** — descarta velhos pregões, foca no recente |
| **Prompt base** | `../../estrategia/PROMPT_BASE_NIGHTCAFE.md` |
| **Referência de formato** | `../IND-F3-01-ROE/ROTEIRO.md` (ritual de 5 blocos, D36) |
| **Fonte técnica** | `veredito-api/.../indicadores/tecnicos/rsi.py` (`RsiCutler`, usa média móvel simples em vez de Wilder; escala 0–100, saída `30`/`70`) |
| **Sessão do canal** | `Reversão e Momento — indicadores técnicos` (planejada — D37) |
| **Personalidade na família** | O **mais sensível** da família: reage rápido, mas pode gerar mais sinais falsos. |
| **Exemplos (bloco 3/4)** | Dentista autônomo (D) · instalador de painéis solares (D, com componente) — `BANCO_EXEMPLOS_MICRONEGOCIOS.md` |

---

## NOTAS DE EDIÇÃO

Ver `NOTAS_EDICAO.md` nesta pasta.

---

## B1 — GANCHO (0:00 – 0:15)

| Áudio | Vídeo |
|---|---|
| "E se o termômetro de fôlego esquecesse o que aconteceu ontem?" | `overlays/ficha.png` entra por baixo |
| "Essa é a diferença do IFR de Cutler." | Lettering `CUTLER` · **pausa 3 s** |

**Tempo:** 15 s · 2 takes · 19 palavras

---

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

**Tempo:** 30 s · 2 takes · 56 palavras

---

## B3 — QUANDO FUNCIONA (0:45 – 1:15)

Quando ele funciona:
- quando dá certo e existe onde você nunca olhou

| Áudio | Vídeo |
|---|---|
| "O dentista teve 3 dias seguidos de consultas canceladas." | `overlays/sucesso-1.png` |
| "Cutler virou no dia 3. Clássico só apitou no dia 9." | `overlays/sucesso-1.png` · **pausa 2 s** |
| "O instalador de painéis solares vendeu 5 sistemas em 7 dias, depois 20 em 10." | `overlays/sucesso-2.png` |
| "Cutler sinalizou a virada no dia 4." | `overlays/sucesso-2.png` · **pausa 2 s** |

**Tempo:** 30 s · 2 takes · 42 palavras

---

## B4 — QUANDO FALHA (1:15 – 1:45)

`overlay/quando-engana.png`
Quando ele engana.
- o tiro que sai por todas as culatas:

| Áudio | Vídeo |
|---|---|
| "O dentista cancelou uma consulta no último minuto. Cutler tocou 35 no dia seguinte." | Gráfico com queda abrupta |
| "Cancelamento isolado não é tendência. Sinal falso." | Lettering `SUSTO ≠ MUDANÇA` |
| "A linha treme mais: memória curta. Pode confundir movimento normal com virada real." | Curva serrilhada · `RUÍDO = SINAIS FALSOS` |
| "Sem 15 pregões de histórico, ele não aparece." | Lettering `MÍN. 15 PREGÕES (14 + 1)` · **pausa 2 s** |

**Tempo:** 30 s · 2 takes · 42 palavras

---

## B5 — AVISO E FECHO (1:45 – 2:00)

| Áudio | Vídeo |
|---|---|
| — | Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO` · **6 s sem voz** |
| "Cutler reage rápido. Mas atenção ao barulho." | Lettering `MAIS REATIVO = MAIS RUÍDO` |

**Tempo:** 15 s · 1 take · 7 palavras

---

## Timing

| Bloco | Início | Duração | Palavras | Derivado (120 ppm) | ppm | Tela sem voz |
|---|---|---|---|---|---|---|
| B1 | 0:00 | 0:15 | 19 | 10 s | 114 | 3 s |
| B2 | 0:15 | 0:30 | 56 | 30 s | 112 | 5 s |
| B3 | 0:45 | 0:30 | 42 | 20 s | 126 | 7 s |
| B4 | 1:15 | 0:30 | 42 | 20 s | 126 | 7 s |
| B5 | 1:45 | 0:15 | 7 | 5 s | 84 | 6 s |
| | **Total** | **2:00** | **166** | **~85 s fala** | **~117 ppm** | **~28 s** |

---

## Texto corrido para decorar

E se o termômetro de fôlego esquecesse o que aconteceu ontem? Essa é a diferença do IFR de Cutler.

Ficha: IFR (ou RSI) de Cutler. Indicador técnico. Família Osciladores e Momentum. Plano Básico do Veredito Invest. Ele é igual ao Clássico, mas usa média móvel simples em vez de Wilder. A escala é a mesma: zero a cem. Saída em 30 e 70. Ele não diz se o negócio é bom.

**QUANDO FUNCIONA:**
O dentista teve 3 dias seguidos de consultas canceladas. Cutler virou no dia 3. Clássico só apitou no dia 15. O instalador de painéis solares vendeu 5 sistemas em 7 dias, depois 20 em 10. Cutler sinalizou a virada no dia 4.

**QUANDO FALHA:**
O dentista cancelou uma consulta no último minuto. Cutler tocou 35 no dia seguinte. Cancelamento isolado não é tendência. Sinal falso. A linha treme mais: memória curta. Pode confundir movimento normal com virada real. Sem 15 pregões de histórico, ele não aparece.

Cutler reage rápido. Mas atenção ao barulho.

---


## IMAGENS — MANIFESTO

| Imagem | Arquivo | Descrição |
|---|---|---|
| Ficha | overlays/ficha.png | Tabela campo/valor 2-col, transparente, com balança e velas |
## Metadados (YouTube)

**Palavra-chave:** `IFR de Cutler` (início do título)

**Título (58 car.):** `IFR de Cutler: o termômetro que esquece o passado`

**Thumbnail:** `MEMÓRIA CURTA` (14 car.) · layout da família Osciladores e Momentum

**Descrição:**

```
O IFR de Cutler é igual ao Clássico, mas usa média móvel simples — mesma escala de zero a cem, saída em 30 e 70. Isso faz a linha tremer mais: bom para quem quer sinal mais cedo, mas pode gerar mais sinais falsos.

Funciona bem quando: tendências mudam rápido e o espectador quer reagir antes (dentista com cancelamentos em sequência, instalador de solar acelerando vendas)
Falha quando: um cancelamento isolado ou a linha que treme geram sinais falsos, ou histórico curto impede o cálculo

00:00 A pergunta
00:15 Ficha e SMA em vez de EMA
00:45 Memória curta vs longa
01:15 Barulho vs sinal
01:45 Educação · Não recomendação

Conteúdo educacional. Não sou analista CNPI e não faço recomendação de compra ou venda. O Veredito Invest é uma calculadora de indicadores técnicos e fundamentalistas de mercado — não constitui recomendação de investimento nem aconselhamento financeiro. Os exemplos são ilustrativos para ensinar: não são projeção nem simulação para o seu caso.

Assista na sessão Reversão e Momento: [link da playlist]

#IFRCutler #IFR #RSI #indicadorestecnicos #educacaofinanceira
```