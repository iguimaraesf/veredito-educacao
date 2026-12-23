# CHECKLIST — IND-T2-02 · RSI de Cutler

Acompanha `ROTEIRO.md` (ritual de 5 blocos). Formato **2 minutos definitivo** (D36), espelho do `IND-T2-01-RSI-CLASSICO`.

---

## ANTES DE GRAVAR

**Equipamento**
- [ ] OBS cena "Câmera" testada · headset em −6 dB · 1920×1080
- [ ] Iluminação, fundo limpo, porta fechada, celular no silencioso

**Conteúdo**
- [ ] Li o texto corrido uma vez em voz alta
- [ ] Sei os 5 blocos e o silêncio obrigatório após cada número
- [ ] Ficha conferida contra o app: nome `RSI de Cutler` (`veredito-front/src/lib/analise/nomesIndicadores.ts`) · família **Osciladores e Momentum** · plano **BÁSICO** (`plano.py` e `veredito-front/src/lib/planos/indicadoresPorPlano.ts`)
- [ ] Sei a diferença central do vídeo: **SMA em vez de suavização de Wilder** → memória curta → linha treme mais
- [ ] Infográficos prontos

**Infográficos necessários**
- [ ] B1: `card-ficha-branco.png` + lettering `CUTLER`
- [ ] B2: ficha com `OSCILADORES E MOMENTUM · BÁSICO` + infográfico `SMA (14) em vez de EMA · 14 PREGÕES` + cartela `NÃO MEDE O NEGÓCIO`
- [ ] B2: duas curvas sobrepostas — Clássico (suave) vs Cutler (serrilhada), sem números no eixo
- [ ] B3: gráfico comparativo `CUTLER DIA 3 · CLÁSSICO DIA 15` (mesma sequência, setas em dias diferentes) + seta `DIA 4 · SINAL` (painéis solares)
- [ ] B4: queda abrupta com `SUSTO ≠ MUDANÇA` · curva serrilhada com `RUÍDO = SINAIS FALSOS` · cartela `MÍN. 15 PREGÕES (14 + 1)`
- [ ] B5: cartela fixa `EDUCAÇÃO · NÃO RECOMENDAÇÃO` (6 s sem voz) + `MAIS REATIVO = MAIS RUÍDO`

⚠️ **Não produzir (D35 / Linha Editorial):** `compra`, `venda`, `direção`, `convicção`, `screener`, `pares`, `número mágico`, `Lista de Ativos`, código Python, ticker real

---

## OS 5 BLOCOS (2 min nominal · ~1:45 com pausas)

| # | Bloco | Duração | Takes | Palavras | ppm | Ideia-chave | ✓ |
|---|---|---:|---:|---:|---:|---|---|
| B1 | Gancho | 15 s | 2 | 19 | 114 | "E se o termômetro esquecesse o que aconteceu ontem?" | [ ] |
| B2 | Ficha | 30 s | 2 | 43 | 129 | SMA em vez de Wilder · Básico · memória curta | [ ] |
| B3 | Quando funciona | 30 s | 2 | 42 | 126 | Dentista: virou dia 3 vs Clássico dia 15 · Solar: sinal dia 4 | [ ] |
| B4 | Quando falha | 30 s | 2 | 42 | 126 | Cancelamento isolado · ruído da linha · mínimo de histórico | [ ] |
| B5 | Aviso e fecho | 15 s | 1 | 7 | 84 | Cartela fixa `EDUCAÇÃO · NÃO RECOMENDAÇÃO` (6 s) | [ ] |

**Diretrizes por bloco**
- **B1:** a pergunta é sobre **esquecer** — não sobre "melhor/pior". Cutler não supera o Clássico, tem personalidade diferente
- **B2:** dizer **média móvel simples**, nunca "SMA" na fala (SMA só no lettering); o lettering `BÁSICO` marca o plano sem citar preço
- **B3:** o argumento é a **comparação de dia** (3 vs 15) — a seta dupla no mesmo gráfico faz o trabalho; falar **sinal/virada**, nunca compra/venda
- **B4:** criticar a **reatividade** do indicador (ruído, sinal falso), nunca a pessoa; "35" é o único número de fala em B4
- **B5:** fim seco. **Sem** oferta, sem menção ao app, sem próximo vídeo

---

## APÓS GRAVAR

- [ ] Assisti todos os blocos — áudio audível, luz OK
- [ ] Silêncio obrigatório: 2–3 s após cada número (dia 3, dia 15, dia 4, 35, 15 pregões)
- [ ] Nenhum termo vetado falado (`compra`, `venda`, `direção`, `convicção`)
- [ ] Cutler nunca apresentado como "melhor" que o Clássico — só "mais cedo, com mais barulho"
- [ ] Export 1080×1920 MP4 (9:16 vertical) · duração entre 1:40 e 2:05

---

## PRÉ-PUBLICAÇÃO

- [ ] Medição de palavras: `py tools/count_indicator_words.py marketing/VIDEOS/IND-T2-02-RSI-CUTLER/ROTEIRO.md` → **153 palavras**, banda 140–180 · nenhum bloco acima de 130 ppm
- [ ] Teste das 4 perguntas (`../../estrategia/LINHA_EDITORIAL.md` §5)
- [ ] Título: **RSI de Cutler: o termômetro que esquece o passado** (50 car.)
- [ ] Thumbnail: `MEMÓRIA CURTA` (14 car.) · layout da família Osciladores e Momentum
- [ ] Descrição colada do `ROTEIRO.md` § Metadados, com `DESCARGA_OFICIAL` e timestamps
- [ ] Tags preenchidas · legenda revisada (conferir números `14`, `3`, `15`, `5`, `7`, `20`, `10`, `4`, `35`)
- [ ] Exemplos registrados no §4 de `../../producao/recursos/BANCO_EXEMPLOS_MICRONEGOCIOS.md` (dentista autônomo · instalador de painéis solares)
- [ ] Sessão **`Reversão e Momento — indicadores técnicos`** criada no YouTube (D37)

---

## PUBLICAÇÃO E DEPOIS

- [ ] Registrar o vídeo em backlog técnico (quando criado) e em `docs/DECISOES.md` se a sessão `Reversão e Momento` for aberta
- [ ] Em 24 h: medir retenção aos 30 s, retenção no bloco B3 (comparação dia 3 vs dia 15) e busca por "RSI de Cutler" (nunca lucro/retorno)

---

## Autoavaliação (3 perguntas, para o comentário fixado)

1. Por que Cutler vira no dia 3 e o Clássico só no dia 15 — e o que se ganha e se perde com isso?
2. Por que uma linha que treme mais gera mais sinais falsos?
3. Se Cutler é plano Básico e o Clássico é Completo, por que "mais cedo" não significa "melhor"?
