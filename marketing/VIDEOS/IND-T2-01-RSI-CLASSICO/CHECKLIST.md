# CHECKLIST — IND-T2-01 · RSI Clássico

Acompanha `ROTEIRO.md` (ritual de 5 blocos). Formato **2 minutos definitivo** (D36), espelho do `IND-F3-01-ROE`.

---

## ANTES DE GRAVAR

**Equipamento**
- [ ] OBS cena "Câmera" testada · headset em −6 dB · 1920×1080
- [ ] Iluminação, fundo limpo, porta fechada, celular no silencioso

**Conteúdo**
- [ ] Li o texto corrido uma vez em voz alta
- [ ] Sei os 5 blocos e o silêncio obrigatório após cada número
- [ ] Ficha conferida contra o app: nome `RSI Clássico` (`veredito-front/src/lib/analise/nomesIndicadores.ts`) · família **Osciladores e Momentum** · plano **COMPLETO** (`plano.py` e `veredito-front/src/lib/planos/indicadoresPorPlano.ts`)
- [ ] Infográficos prontos

**Infográficos necessários**
- [ ] B1: `card-ficha-branco.png` + lettering `RSI CLÁSSICO ou IFR CLÁSSICO`
- [ ] B2: ficha com `OSCILADORES E MOMENTUM · COMPLETO`, `0–100 · WILDER · 14 PREGÕES`, faixas `≤ 30` e `≥ 70`, cartela `NÃO MEDE O NEGÓCIO`
- [ ] B3: barra 0–100 com as setas `28 → 32 · SINAL` (motoboy) e `35 → 42 · SINAL` (quiosque)
- [ ] B4: gráfico abrupto → plano em 30 (`SUSTO ≠ MUDANÇA`) · gráfico em V `60 → 35 → 55` (`SAZONAL ≠ TENDÊNCIA`) · cartela `MÍN. 15 PREGÕES (14 + 1)`
- [ ] B5: cartela fixa `EDUCAÇÃO · NÃO RECOMENDAÇÃO` (6 s sem voz) + `1 INDICADOR · 1 PERGUNTA`

⚠️ **Não produzir (D35 / Linha Editorial):** `compra`, `venda`, `direção`, `convicção`, `14.5`, `0.2`, `0.15`, `screener`, `pares`, `sem dado ≠ 0`, `número mágico`, `Lista de Ativos`, código Python, `ALZR11`

---

## OS 5 BLOCOS (2 min nominal · ~1:48 com pausas)

| # | Bloco | Duração | Takes | Palavras | ppm | Ideia-chave | ✓ |
|---|---|---:|---:|---:|---:|---|---|
| B1 | Gancho | 15 s | 2 | 20 | 120 | "Já esgotou o cansaço ou segue desgastado?" | [ ] |
| B2 | Ficha | 30 s | 2 | 54 | 130 | Nome · Osciladores e Momentum · Completo · 14 pregões · 0–100 | [ ] |
| B3 | Quando funciona | 30 s | 2 | 42 | 126 | `28 → 32` · `35 → 42` — virada após dias seguidos | [ ] |
| B4 | Quando falha | 30 s | 2 | 51 | 122 | Susto isolado · sazonal conhecido · mínimo de histórico | [ ] |
| B5 | Aviso e fecho | 15 s | 1 | 7 | 84 | Cartela fixa `EDUCAÇÃO · NÃO RECOMENDAÇÃO` (6 s) | [ ] |

**Diretrizes por bloco**
- **B1:** uma pergunta direta, sem promessa de armadilha
- **B2:** escala e faixas na tela + tradução simples na fala, sem jargão
- **B3:** a sequência numérica (`28 → 32`, `35 → 42`) faz o argumento. Falar **sinal**, nunca compra/venda
- **B4:** criticar a **leitura** do indicador (susto, sazonalidade), nunca a pessoa
- **B5:** fim seco. **Sem** oferta, sem menção ao app, sem próximo vídeo

---

## APÓS GRAVAR

- [ ] Assisti todos os blocos — áudio audível, luz OK
- [ ] Silêncio obrigatório: 2–3 s após cada número ou transição de zona
- [ ] Nenhum termo vetado falado (`compra`, `venda`, `direção`, `convicção`)
- [ ] Export 1080×1920 MP4 (9:16 vertical) · duração entre 1:40 e 2:05

---

## PRÉ-PUBLICAÇÃO

- [ ] Medição de palavras: `py tools/count_indicator_words.py marketing/VIDEOS/IND-T2-01-RSI-CLASSICO/ROTEIRO.md` → **174 palavras**, banda 140–180 · nenhum bloco acima de 130 ppm
- [ ] Teste das 4 perguntas (`../../estrategia/LINHA_EDITORIAL.md` §5)
- [ ] Título: **RSI Clássico: quando o micro-negócio esgota o cansaço** (58 car.)
- [ ] Thumbnail: `ESGOTAÇÃO ≠ OPORTUNIDADE` (21 car.) · layout da família Osciladores e Momentum
- [ ] Descrição colada do `ROTEIRO.md` § Metadados, com `DESCARGA_OFICIAL` e timestamps
- [ ] Tags preenchidas · legenda revisada (conferir números `28`, `32`, `35`, `42`, `30`, `60`, `55`, `15`, `14`, `100`)
- [ ] Exemplos registrados no §4 de `../../producao/recursos/BANCO_EXEMPLOS_MICRONEGOCIOS.md` (motoboy · quiosque · marido de aluguel · locadora de kit festa)
- [ ] Sessão **`Reversão e Momento — indicadores técnicos`** criada no YouTube (D37)

---

## PUBLICAÇÃO E DEPOIS

- [ ] Registrar o vídeo em backlog técnico (quando criado) e em `docs/DECISOES.md` se a sessão `Reversão e Momento` for aberta
- [ ] Em 24 h: medir retenção aos 30 s, retenção no bloco B3 (exemplos) e busca por "RSI Clássico" (nunca lucro/retorno)

---

## Autoavaliação (3 perguntas, para o comentário fixado)

1. Por que três dias de chuva geram sinal e um cancelamento de último minuto não?
2. Qual é a diferença entre um padrão sazonal conhecido e uma mudança de tendência?
3. Por que um indicador técnico não responde se o negócio é bom?
