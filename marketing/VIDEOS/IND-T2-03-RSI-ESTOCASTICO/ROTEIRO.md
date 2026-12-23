# ROTEIRO — IND-T2-03 · IFR Estocástico

| Campo | Valor |
|---|---|
| **Série** | Série dos Indicadores Técnicos · família **Osciladores e Momentum** (T2) |
| **Formato** | **2:00** (feed vertical / busca) · tolerável 1:40–2:05 |
| **Trilha** | A (canal aberto) · aquisição |
| **Palavra-chave** | `IFR Estocástico` (início do título) |
| **Analogia** | **Lupa no fôlego recente** — compara o IFR de hoje com o piso/teto dos últimos dias |
| **Prompt base** | `../../estrategia/PROMPT_BASE_NIGHTCAFE.md` |
| **Referência de formato** | `../IND-F3-01-ROE/ROTEIRO.md` (ritual de 5 blocos, D36) |
| **Fonte técnica** | `veredito-api/.../indicadores/tecnicos/rsi.py` (`RsiEstocastico`, chave `rsi_estocastico`, escala 0–1, saída `0.20`/`0.80`) |
| **Sessão do canal** | `Reversão e Momento — indicadores técnicos` (planejada — D37) |
| **Personalidade na família** | O **sensível de zoom**: apita antes do Clássico, mas com mais barulho. |
| **Exemplos (bloco 3/4)** | Barbeiro na garagem de casa (D) · capinha de celular no metrô (A) — `BANCO_EXEMPLOS_MICRONEGOCIOS.md` |

---

## NOTAS DE EDIÇÃO

Ver `NOTAS_EDICAO.md` nesta pasta.

---

## B1 — GANCHO (0:00 – 0:15)

| Áudio | Vídeo |
|---|---|
| "E se você desse um zoom para sentir o cansaço dos preços mais cedo?" | `overlays/ficha.png` entra por baixo |
| "Essa é a ideia do IFR Estocástico." | Lettering `IFR ESTOCÁSTICO` · **pausa 3 s** |

**Tempo:** 15 s · 2 takes · 19 palavras

---

## B2 — FICHA (0:15 – 0:45)

Vamos desenrolar esse novelo.

| Áudio | Vídeo |
|---|---|
| "Ficha: IFR (ou RSI) Estocástico. Indicador técnico." | `overlays/ficha.png` — nome por cima |
| "Família Osciladores e Momentum. Plano Básico do Veredito Invest." | Lettering `BÁSICO` |
| "Em vez de olhar o preço direto, ele olha o próprio índice recente." | Ícone lupa sobre a curva do índice · discreto `ESCALA 0–1 · JANELA 14` · **pausa 3 s** |
| "Pergunta se hoje está perto do piso ou do teto dos últimos dias." | Barra simples `PISO 0,20` — `TETO 0,80` · lettering `SAÍDA 0,20 / 0,80` · **pausa 2 s** |
| "Ele não diz se o negócio é bom." | Lettering `NÃO MEDE O NEGÓCIO` |

**Tempo:** 30 s · 2 takes · 48 palavras

---

## B3 — QUANDO FUNCIONA (0:45 – 1:15)

Quando ele funciona:
- exemplos de empresários do bairro

| Áudio | Vídeo |
|---|---|
| "O barbeiro viu a agenda virar: três dias cheios, três vazios." | Gráfico de agenda → curva oscilante |
| "Estocástico apitou no dia 3. Clássico só no dia 4." | Gráfico comparando IFR Clássico vs Estocástico · **pausa 2 s** |
| "Porque ele compara: 'hoje está mais baixo que os últimos 14 dias?'" | Setas mostrando janela de 14 dias |
| "A capinha no metrô saltou de 5 para 20 em 3 dias: índice de 0,15 a 0,85." | Gráfico subindo rápido · **pausa 2 s** |
| — | Texto `ANTES = SINAL MAIS CEDO` · **3 s sem voz** |

**Tempo:** 30 s · 2 takes · 50 palavras

---

## B4 — QUANDO FALHA (1:15 – 1:45)

Quando ele engana.
- o que ninguém posta no feed:

| Áudio | Vídeo |
|---|---|
| "Um buraco de agenda num dia isolado: o índice tocou 0,90 no dia seguinte." | Gráfico com pico |
| "Mas foi um dia só, não tendência. Sinal falso." | Lettering `SUSTO ≠ MUDANÇA` |
| "Em ativos parados, ocupa muita faixa de sinal." | Gráfico plano com várias zonas 0,20/0,80 |
| "Sem 28 pregões de histórico, ele não aparece." | Lettering `MÍN. 28 PREGÕES (14 + 14)` |

**Tempo:** 30 s · 2 takes · 38 palavras

---

## B5 — AVISO E FECHO (1:45 – 2:00)

| Áudio | Vídeo |
|---|---|
| — | Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO` · **6 s sem voz** |
| "Estocástico é para quem quer sinal mais cedo. Mas cuidado: mais cedo pode ser mais engano." | Lettering `MAIS CEDO = MAIS BARULHO` |

**Tempo:** 15 s · 1 take · 17 palavras

---

## Timing

| Bloco | Início | Duração | Palavras | Derivado (120 ppm) | ppm | Tela sem voz |
|---|---|---|---|---|---|---|
| B1 | 0:00 | 0:15 | 19 | 10 s | 114 | 3 s |
| B2 | 0:15 | 0:30 | 48 | 25 s | 115 | 7 s |
| B3 | 0:45 | 0:30 | 50 | 25 s | 120 | 8 s |
| B4 | 1:15 | 0:30 | 38 | 20 s | 114 | 7 s |
| B5 | 1:45 | 0:15 | 17 | 10 s | 102 | 7 s |
| | **Total** | **2:00** | **172** | **~85 s fala** | **~78 ppm** | **~31 s** |

---

## Texto corrido para decorar

E se você desse um zoom para sentir o cansaço mais cedo? Essa é a ideia do IFR Estocástico.

Ficha: IFR (ou RSI) Estocástico. Indicador técnico. Família Osciladores e Momentum. Plano Básico do Veredito Invest. Em vez de olhar o preço direto, ele olha o próprio índice recente. Ele não diz se o negócio é bom.

**QUANDO FUNCIONA:**
O barbeiro teve a agenda virar: três dias cheios, três vazios. Estocástico apitou no dia 3. Clássico só no dia 4. Porque ele compara: 'hoje está mais baixo que os últimos 14 dias?'. A capinha no metrô saltou de 5 para 20 unidades em 3 dias: índice de 0,15 a 0,85. O sinal apitou antes que o Clássico reconhecesse a virada.

**QUANDO FALHA:**
Um buraco de agenda num dia isolado: o índice tocou 0,90 no dia seguinte. Mas foi um dia só, não tendência. Sinal falso. Em ativos parados, ocupa muita faixa de sinal. Sem 28 pregões de histórico, ele não aparece.

Estocástico é para quem quer sinal mais cedo. Mas cuidado: mais cedo pode ser mais engano.

---


## IMAGENS — MANIFESTO

| Imagem | Arquivo | Descrição |
|---|---|---|
| Ficha | overlays/ficha.png | Tabela campo/valor 2-col, transparente, com balança e velas |
## Metadados (YouTube)

**Palavra-chave:** `IFR Estocástico` (início do título)

**Título (58 car.):** `IFR Estocástico: o indicador que mede o próprio índice`

**Thumbnail:** `MAIS CEDO = MAIS BARULHO` (21 car.) · layout da família Osciladores e Momentum

**Descrição:**

```
O IFR Estocástico dá um zoom no fôlego recente: compara o IFR de hoje com o piso e o teto dos últimos dias.

Ele avisa mais cedo que o IFR Clássico — mas, como toda lupa, gera mais barulho quando o ativo anda nervoso ou de lado.

Funciona bem quando: tendências curtas e reversões rápidas importam (barbeiro com agenda virando em 3 dias, capinha no metrô vendendo rápido)
Falha quando: um dia isolado gera falso positivo ou histórico curto não permite cálculo

00:00 A pergunta
00:15 Ficha: lupa no índice recente
00:45 Piso e teto
01:15 Velocidade e barulho
01:45 Educação · Não recomendação

Conteúdo educacional. Não sou analista CNPI e não faço recomendação de compra ou venda. O Veredito Invest é uma calculadora de indicadores técnicos e fundamentalistas de mercado — não constitui recomendação de investimento nem aconselhamento financeiro. Os exemplos são ilustrativos para ensinar: não são projeção nem simulação para o seu caso.

Assista na sessão Reversão e Momento: [link da playlist]

#IFREstocastico #StochRSI #IFR #RSI #indicadorestecnicos #educacaofinanceira
```