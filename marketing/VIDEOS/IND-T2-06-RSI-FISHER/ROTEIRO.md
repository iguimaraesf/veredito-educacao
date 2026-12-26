# ROTEIRO — IND-T2-06 · IFR de Fisher

| Campo | Valor |
|---|---|
| **Série** | Série dos Indicadores Técnicos · família **Osciladores e Momentum** (T2) |
| **Formato** | **2:00** (feed vertical / busca) · tolerável 1:40–2:05 |
| **Trilha** | A (canal aberto) · aquisição |
| **Palavra-chave** | `IFR de Fisher` (início do título) |
| **Analogia** | **Conversor de fase** — traduz o que o RSI comum tenta mas não diz em termos de ângulo |
| **Prompt base** | `../../estrategia/PROMPT_BASE_NIGHTCAFE.md` |
| **Referência de formato** | `../IND-F3-01-ROE/ROTEIRO.md` (ritual de 5 blocos, D36) |
| **Fonte técnica** | `veredito-api/.../indicadores/tecnicos/rsi.py` (`RsiFisher`, transformada logarítmica; escala 0–1, saída `0.20`/`0.80`) |
| **Sessão do canal** | `Reversão e Momento — indicadores técnicos` (planejada — D37) |
| **Personalidade na família** | O **radical**: oscilações fortes, menos frequentes, mas intensas. |
| **Exemplos (bloco 3/4)** | Passeador de cachorro (D) — funciona; reserva de aniversário (D) — falha — `BANCO_EXEMPLOS_MICRONEGOCIOS.md` |

## NOTAS DE EDIÇÃO

Ver `NOTAS_EDICAO.md` nesta pasta.

## B1 — GANCHO (0:00 – 0:15)

| Áudio | Vídeo |
|---|---|
| "E se o RSI comum não mostrasse a mudança de direção em termos de ângulo?" | `overlays/ficha.png` entra por baixo |
| "Essa é a tradução do IFR Fisher." | Lettering `FISHER · CONVERSOR DE FASE` · **pausa 3 s** |

**Tempo:** 15 s · 2 takes · 22 palavras

## B2 — FICHA (0:15 – 0:45)

Vamos traduzir o que o mercado tenta nos dizer.

| Áudio | Vídeo |
|---|---|
| "Ficha: Índice de força relativa - IFR (ou RSI) de Fisher. Indicador técnico." | `overlays/ficha.png` — nome por cima |
| "Família Osciladores e Momentum. Plano Básico do Veredito Invest." | Lettering `BÁSICO` |
| "Ele transforma o RSI padrão num oscilador de fase." | Infográfico `RSI → FISHER: L → ângulo` · **pausa 3 s** |
| "Zona: 0.20 a 0.80. Fora do comum." | Lettering `SAÍDA 0,20 / 0,80` · **pausa 2 s** |
| "Ele não diz se o negócio é bom." | Lettering `NÃO MEDE O NEGÓCIO` |

**Tempo:** 30 s · 2 takes · 46 palavras

## B3 — QUANDO FUNCIONA (0:45 – 1:15)

Quando ele funciona:
- exemplos práticos do dia a dia

| Áudio | Vídeo |
|---|---|
| "O passeador de cachorro viu a rota mudar: dois dias seguidos de mesma rota, nova direção." | `overlays/sucesso-1.png` |
| "Fisher deu a primeira inflexão no dia 2, confirmado no dia 3." | `overlays/sucesso-1.png` · **pausa 2 s** |
| "O que o RSI comum não diz, Fisher revela em ângulo." | `escala-0-1.png` · lettering `ÂNGULO = ALERTA ANTICIPADO` · **pausa 2 s** |
| "Para quem cuida de pets, antecipar a rota faz toda diferença." | Texto `ÂNGULO = SINAL CEDO` |
| "Para o passeador, antecipar a rota é ajustar a volta." | `overlays/sucesso-1.png` |

**Tempo:** 30 s · 2 takes · 60 palavras

## B4 — QUANDO FALHA (1:15 – 1:45)

Quando ele engana.
- o evento que parece mudança mas não é:

| Áudio | Vídeo |
|---|---|
| "Reserva de aniversário: família num fim de semana inteiro, índice tocou 0.90 no domingo." | `overlays/falha-1.png` |
| "Mas segunda-feira voltou ao normal: foi só um pico, não mudança de tendência." | `overlays/falha-1.png` · **pausa 2 s** |
| "Fisher amplifica: o que parece virada é só ruído de fim de semana." | Lettering `PICO ≠ MUDANÇA` |
| "Para calcular, precisa de 21 pregões mínimos. Sem histórico, ele não aparece." | Lettering `MÍN. 21 PREGÕES (14 + 7)` · **pausa 2 s** |

**Tempo:** 30 s · 2 takes · 52 palavras

## B5 — AVISO E FECHO (1:45 – 2:00)

| Áudio | Vídeo |
|---|---|
| — | Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO` · **6 s sem voz** |
| "Fisher é para quem quer sinais fortes. Mas ângulo errado vira ruído." | Lettering `ÂNGULO ERRADO = RUÍDO` |

**Tempo:** 15 s · 1 take · 12 palavras

## Timing

| Bloco | Início | Duração | Palavras | Derivado (120 ppm) | ppm | Tela sem voz |
|---|---|---|---|---|---|---|
| B1 | 0:00 | 0:15 | 22 | 10 s | 132 | 5 s |
| B2 | 0:15 | 0:30 | 46 | 25 s | 110 | 5 s |
| B3 | 0:45 | 0:30 | 60 | 30 s | 120 | 0 s |
| B4 | 1:15 | 0:30 | 52 | 25 s | 125 | 5 s |
| B5 | 1:45 | 0:15 | 12 | 5 s | 144 | 10 s |
| | **Total** | **2:00** | **192** | **~95 s fala** | **~121 ppm** | **~25 s** |

## Texto corrido para decorar

E se o RSI comum não mostrasse a mudança de direção em termos de ângulo? Essa é a tradução do IFR Fisher.

Ficha: IFR (ou RSI) de Fisher. Indicador técnico. Família Osciladores e Momentum. Plano Básico do Veredito Invest. Ele transforma o RSI padrão num oscilador de fase. Zona: 0.20 a 0.80. Fora do comum. Ele não diz se o negócio é bom.

**QUANDO FUNCIONA:**
O passeador de cachorro viu a rota mudar: dois dias seguidos de mesma rota, nova direção. Fisher deu a primeira inflexão no dia 2, confirmado no dia 3. O que o RSI comum não diz, Fisher revela em ângulo. Para quem cuida de pets, antecipar a rota faz toda diferença. Para o passeador, antecipar a rota é ajustar a volta.

**QUANDO FALHA:**
Reserva de aniversário: família num fim de semana inteiro, índice tocou 0.90 no domingo. Mas segunda-feira voltou ao normal: foi só um pico, não mudança de tendência. Fisher amplifica: o que parece virada é só ruído de fim de semana. Para calcular, precisa de 21 pregões mínimos. Sem histórico, ele não aparece.

Fisher é para quem quer sinais fortes. Mas ângulo errado vira ruído.

## IMAGENS — MANIFESTO

| Imagem | Arquivo | Descrição |
|---|---|---|
| Ficha | overlays/ficha.png | Tabela campo/valor 2-col, transparente, com balança e velas |

## Metadados (YouTube)

**Palavra-chave:** `IFR de Fisher` (início do título)

**Título (58 car.):** `IFR de Fisher: o conversor de fase do RSI`

**Thumbnail:** `ÂNGULO = ALERTA ANTICIPADO` (25 car.) · layout da família Osciladores e Momentum · arquivo: `thumbnail.png` (1008×1792, gerada pela skill)

**Descrição:**

```
O IFR de Fisher traduz o RSI padrão em termos de ângulo de fase — sinaliza viradas com mais antecedência e intensidade, mas também traz mais sinais falsos.

Funciona bem quando: reversões de direção são raras e valem antecipar (passeador de cachorro com rota mudando em 2 dias)
Falha quando: um fim de semana longo parece mudança (reserva de aniversário) ou histórico curto impede cálculo

00:00 A pergunta
00:15 Ficha e RSI → Fisher
00:45 Ângulo de fase
01:15 Análise vs ruído
01:45 Educação · Não recomendação

Conteúdo educacional. Não sou analista CNPI e não faço recomendação de compra ou venda. O Veredito Invest é uma calculadora de indicadores técnicos e fundamentalistas de mercado — não constitui recomendação de investimento nem aconselhamento financeiro. Os exemplos são ilustrativos para ensinar: não são projeção nem simulação para o seu caso.

Assista na sessão Reversão e Momento: [link da playlist]

#IFFisher #Fisher #RSI #indicadorestecnicos #educacaofinanceira
```