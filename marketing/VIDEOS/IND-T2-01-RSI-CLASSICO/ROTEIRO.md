# ROTEIRO — IND-T2-01 · IFR Clássico

| Campo | Valor |
|---|---|
| **Série** | Série dos Indicadores Técnicos · família **Osciladores e Momentum** (T2) |
| **Formato** | **2:00** (feed vertical / busca) · tolerável 1:40–2:05 |
| **Trilha** | A (canal aberto) · aquisição |
| **Palavra-chave** | `IFR Clássico` (início do título) |
| **Analogia** | **Termômetro de fôlego** — funciona como um termômetro para micro-negócios |
| **Prompt base** | `../../estrategia/PROMPT_BASE_NIGHTCAFE.md` |
| **Referência de formato** | `../IND-F3-01-ROE/ROTEIRO.md` (ritual de 5 blocos, D36) |
| **Fonte técnica** | `veredito-api/.../indicadores/tecnicos/rsi.py` (`RsiClassico`, correção de 09/08/2026) |
| **Sessão do canal** | `Reversão e Momento — indicadores técnicos` (planejada — D37) |
| **Personalidade na família** | O **equilibrado** que guarda memória longa (Wilder). Num dia de queda, nunca sobe para fora da zona de exagero. |
| **Exemplos (bloco 3/4)** | Motoboy (C, chuva) · quiosque de troca de tela (A, 40% menos) — funciona; marido de aluguel (D, cancelamento) · locadora de kit festa (E, dia das mães) — falha — `BANCO_EXEMPLOS_MICRONEGOCIOS.md` |

---

## NOTAS DE EDIÇÃO

Ver `NOTAS_EDICAO.md` nesta pasta.

---

## B1 — GANCHO (0:00 – 0:15)

| Áudio | Vídeo |
|---|---|
| "As vendas de um negócio caíram vários dias seguidos. Já acabou o perrengue ou segue ladeira abaixo?" | `overlays/lettering-rsi-classico.png` entra por baixo |
| "Essa é a pergunta do IFR Clássico." | `overlays/lettering-rsi-classico.png` · **pausa 3 s** |

**Tempo:** 15 s · 2 takes · 23 palavras

---

## B2 — FICHA (0:15 – 0:45)

Vamos abrir o capô desse índice.

| Áudio | Vídeo |
|---|---|
| "Ficha: IFR - Índice de Força Relativa (ou RSI) Clássico. Indicador técnico" | `overlays/ficha.png` — nome por cima |
| "Família Osciladores  e Momentum. Plano Avançado do Veredito Invest." | `overlays/ficha.png` |
| "Ele funciona como um termômetro de fôlego: mede quando o negócio ficou exagerado de um lado." | `overlays/ficha.png` · **pausa 3 s** |
| "varia de 0 a 100. 30 é baixo = preço caiu demais. 70 é alto = excesso de otimismo." | `escala-rsi.png` **pausa 2 s** |
| "Ele não diz se o negócio é bom." | Lettering `NÃO MEDE O NEGÓCIO` · **pausa 2 s** |

**Tempo:** 30 s · 2 takes · 64 palavras

---

## B3 — QUANDO FUNCIONA (0:45 – 1:15)

Quando ele funciona:
- exemplos absurdos

| Áudio | Vídeo |
|---|---|
| "O motoboy teve 3 dias de chuva: Índice caiu para 28." | `overlays/sucesso-1.png` |
| "No 4º dia, a chuva acabou. Subiu para 32, com tendência de subir mais." | `overlays/sucesso-1.png` · **pausa 3 s** |
| "O quiosque vendeu 40% menos celulares antigos: índice em 35 por 10 dias." | `overlays/sucesso-2.png` |
| "No dia 15, virou: subiu para 42." | `overlays/sucesso-2.png` · **pausa 2 s** |

**Tempo:** 30 s · 2 takes · 45 palavras

---

## B4 — QUANDO FALHA (1:15 – 1:45)

`overlays/quando-engana.png`

Quando ele engana.
- o que ninguém te conta:

| Áudio | Vídeo |
|---|---|
| "O marido de aluguel perdeu um cliente no último minuto (R$ 400). Índice caiu para 30 no mesmo dia." | `overlays/falha-1.png` |
| "Cancelamento isolado não é tendência." | `overlays/falha-1.png` · **pausa 2 s** |
| "Na locadora de kit festa, o dia das mães rendeu menos: parecia queda, mas voltou ao normal." | `overlays/falha-2.png` |
| "Sem histórico, ele não aparece." | `overlays/minimo.png` · **pausa 2 s** |

**Tempo:** 30 s · 2 takes · 51 palavras

---

## B5 — AVISO E FECHO (1:45 – 2:00)

| Áudio | Vídeo |
|---|---|
| — | `overlays/disclaimer.png` · **6 s sem voz** |

**Tempo:** 15 s · 0 takes de voz · 0 palavras · só cartela

---

## Timing

| Bloco | Início | Duração | Palavras | Derivado (120 ppm) | ppm | Tela sem voz |
|---|---|---|---|---|---|---|
| B1 | 0:00 | 0:15 | 23 | 10 s | 138 | 5 s |
| B2 | 0:15 | 0:30 | 64 | 30 s | 128 | 5 s |
| B3 | 0:45 | 0:30 | 45 | 20 s | 135 | 10 s |
| B4 | 1:15 | 0:30 | 51 | 25 s | 122 | 5 s |
| B5 | 1:45 | 0:15 | 0 | 0 s | — | 15 s |
| | **Total** | **2:00** | **183** | **~85 s fala** | **~125 ppm** | **~40 s** |

> Contagem medida por `py tools/count_indicator_words.py` (fala dentro de aspas nos blocos B1–B5).
> B1 e B3 passam do teto de 130 ppm: cortar uma ideia na locução ou deixar a cartela segurar.

---

## Texto corrido para decorar

As vendas de um negócio caíram vários dias seguidos. Já acabou o perrengue ou segue ladeira abaixo? Essa é a pergunta do IFR Clássico.

Vamos abrir o capô desse índice. Ficha: IFR - Índice de Força Relativa (ou RSI) Método Clássico. Indicador técnico. Família Osciladores e Momentum. Plano Avançado do Veredito Invest. Ele funciona como um termômetro de fôlego: mede quando o negócio ficou exagerado de um lado. Varia de 0 a 100. 30 é baixo = preço caiu demais. 70 é alto = excesso de otimismo. Ele não diz se o negócio é bom.

**QUANDO FUNCIONA — exemplos absurdos:**
O motoboy teve 3 dias de chuva: índice caiu para 28. No 4º dia, a chuva acabou. Subiu para 32, com tendência de subir mais. O quiosque vendeu 40% menos celulares antigos: índice em 35 por 10 dias. No dia 15, virou: subiu para 42.

**QUANDO FALHA — o que ninguém te conta:**
O marido de aluguel perdeu um cliente no último minuto (R$ 400). Índice caiu para 30 no mesmo dia. Cancelamento isolado não é tendência: ficou 3 dias em 30. Na locadora de kit festa, o dia das mães rendeu menos: parecia queda, mas voltou ao normal. Sem histórico, ele não aparece.

---

## Metadados (YouTube)

**Palavra-chave:** `IFR Clássico` (início do título)

**Título (58 car.):** `IFR Clássico: quando o micro-negócio esgota o cansaço`

**Thumbnail:** `ESGOTADO ≠ OPORTUNIDADE` (21 car.) · layout da família Osciladores e Momentum · arquivo: `capa_ifr.png` (capa premium GIMP, 1008×1792)

**Descrição:**

```
O IFR Clássico funciona como um termômetro de fôlego: mostra quando o negócio ficou exagerado de um lado — e avisa quando a tendência começa a aliviar.

Funciona bem quando: movimento sustentado por vários dias, com tempo suficiente para o indicador reagir (motoboy com chuva, quiosque com nova geração de celular)
Falha quando: reação a evento único ou padrão sazonal conhecido (cancelamento de cliente, dia das mães)

00:00 A pergunta
00:15 Ficha: termômetro de fôlego
00:45 Quando funciona: motoboy e quiosque
01:15 Quando falha: cancelamento e sazonal
01:45 Educação · Não recomendação

Conteúdo educacional. Não sou analista CNPI e não faço recomendação de compra ou venda. O Veredito Invest é uma calculadora de indicadores técnicos e fundamentalistas de mercado — não constitui recomendação de investimento nem aconselhamento financeiro. Os exemplos são ilustrativos para ensinar: não são projeção nem simulação para o seu caso.

Assista na sessão Reversão e Momento: [link da playlist]

#IFRClássico #IFR #RSI #indicadorestecnicos #educacaofinanceira
```