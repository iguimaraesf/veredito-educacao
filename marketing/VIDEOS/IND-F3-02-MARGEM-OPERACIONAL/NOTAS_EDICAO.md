# NOTAS DE EDIÇÃO — IND-F3-02 · Margem Operacional

**Roteiro v2 (reescrito sob D35, 12/12/2026):** 620 palavras faladas → **5:10** nominal
(310 s a ~120 ppm). Banda da série: **520–640 palavras** ≈ 4:20–5:20 reais.

O v1 media **755 palavras / 6:18** nominal e continha convicção, pares, abstenção,
"sem número mágico", "a comparação é justa" e "Lista de Ativos" — todos removidos (D35).

---

## Infográficos a montar

### B3 — Ficha do indicador
- Card fixo da série: `MARGEM OPERACIONAL · RENTABILIDADE · BÁSICO`
- Fórmula na tela: `(RECEITA − CUSTO − DESPESA) ÷ RECEITA`
- Linha de metas: ✔ atividade principal dá dinheiro / ✘ dívida · ✘ imposto · ✘ preço
- Cartela sem fala no fim do bloco: `BRUTA → OPERACIONAL → LÍQUIDA`

### B4 — A escada (peça nova deste vídeo)
- **Uma arte só, em quatro estados**, avançando sempre para frente (nunca voltar atrás):
  1. `R$ 100` — a venda
  2. barra perde o custo direto → `MARGEM BRUTA`
  3. barra perde o custo de operar → `MARGEM OPERACIONAL`
  4. barra perde juros e imposto → `MARGEM LÍQUIDA`
- Cartela final: `ONDE ENCOLHE > QUANTO É`

### B5 — Duda × Léo
- **Arte em dois lados, um take só:**
  - Topo comum: `VENDA R$ 12.000` · `OPERAR R$ 3.600`
  - Lado Duda: `INGREDIENTE R$ 4.800` → `3.600 ÷ 12.000 = 30%`
  - Lado Léo: `INGREDIENTE R$ 6.000` → `2.400 ÷ 12.000 = 20%`
- Cartelas: `MESMA VENDA · MESMO PREÇO` e `MEDE A FATIA · NÃO O MOTIVO`
- B-roll de cozinha/pote **genérico**, sem marca e sem pessoa identificável. Duda e Léo não
  aparecem: são letterings com os números ao lado.
- Não reaproveitar a arte do ROE (impressora 3D) — a linguagem visual do B5 é cozinha.

### B6 — A régua
- Cartela fixa `ABAIXO · MEDIANA · ACIMA`, com a marca da barra se movendo pelas três posições
  (a barra é vista, não narrada).
- **Sem** indústria, setor, bolsa, pares, convicção, abstenção. Se qualquer uma dessas palavras
  aparecer na tela, refazer a peça.

### B7 — A armadilha
- Cartelas: `O QUE MAQUIA A MARGEM` → `PREÇO DO MUNDO ≠ EFICIÊNCIA` → `POR QUÊ, NÃO QUANTO`
- Número do B5 reaproveitado: `4.800 → 3.600 · MARGEM 30% → 40%`
- `EMPRESTADA ≠ RENTÁVEL` e `MARGEM BOA ≠ SOBRA NO FIM`: **só cartela**, sem linha falada.

### B8
- Cartela fixa `EDUCAÇÃO · NÃO RECOMENDAÇÃO`, 10 s, sem fala. É o aviso da série inteira:
  gravar uma vez e reaproveitar nos 66.

---

## Timing por bloco (620 palavras ÷ ~120 ppm, arredondado a 5 s)

| Bloco | Palavras | ppm | Duração |
|---|---:|---:|---:|
| B1 | 32 | 128 | 0:15 |
| B2 | 38 | 114 | 0:20 |
| B3 | 91 | 121 | 0:45 |
| B4 | 102 | 122 | 0:50 |
| B5 | 151 | 121 | 1:15 |
| B6 | 44 | 106 | 0:25 |
| B7 | 104 | 125 | 0:50 |
| B8 | 0 | — | 0:10 |
| B9 | 58 | 116 | 0:30 |
| **Total** | **620** | | **5:10** |

Nenhum bloco passa do teto de **130 ppm**. B1 (128) e B7 (125) são os apertados: se a locução
correr mais devagar, a cartela assume a segunda ideia do bloco.

Medição: `py tools/count_indicator_words.py marketing/VIDEOS/IND-F3-02-MARGEM-OPERACIONAL/ROTEIRO.md`

---

## Corte 1:45 (do mesmo take)

| Bloco | O que entra | O que sai (vira cartela) |
|---|---|---|
| B1 | Inteiro, sem a promessa falada da armadilha | — |
| B2 | **Cortado inteiro** | — |
| B3 | Nome + família + fórmula + "antes de juros e imposto" | "não serve pra" |
| B4 | Começo (`R$ 100`) e fim (onde encolhe) | Os dois cortes intermediários falados |
| B5 | Só a conta: 30% × 20%, com `VENDA R$ 12.000` no topo | A linha de comparabilidade falada — `MESMA VENDA · MESMO PREÇO` fica na tela |
| B6 | **Cortado** | `ABAIXO · MEDIANA · ACIMA` aparece 2 s como cartela |
| B7 | Commodities + o 40% emprestado da Duda | `POR QUÊ, NÃO QUANTO`, `MARGEM BOA ≠ SOBRA NO FIM` |
| B8 | Cartela fixa (não falada) | — |
| B9 | App + fecho de uma linha | Os três nomes dos complementares viram lettering |

**Alvo 1:45, tolerável 1:40–1:55.**

---

## Cartelas aposentadas (D35) — não devem aparecer em nenhum vídeo

| Aposentada | O que entra no lugar |
|---|---|
| `SEM NÚMERO MÁGICO` | Nada: quem ensina a ler é a régua |
| `INDÚSTRIA → SETOR → BOLSA` | `ABAIXO · MEDIANA · ACIMA` |
| `PARES ≠ CONCORRENTES` | Nada: o grupo de comparação não é explicado no vídeo |
| `SEM DADO ≠ ZERO` | Nada: abstenção não existe no conteúdo |
| `CONVICÇÃO = EVIDÊNCIA` | Nada: convicção não existe no conteúdo |
| `LISTA DE ATIVOS` | "na tela do app", "a coluna que você escolheu" |
| `IRMÃOS` | "indicadores complementares" |

---

## Divergências v1 → v2 resolvidas

1. **B6:** v1 tinha 45 s explicando pares, convicção e abstenção; v2 tem 25 s de régua de posição.
2. **B4:** v1 tinha 30 s; v2 tem 50 s — a escada passou a ser o bloco que dá unidade à família.
3. **B9:** v1 dizia "Lista de Ativos" e "irmãos"; v2 nomea os complementares e cita o app uma vez.
4. **B5:** v1 comparava dois anos do mesmo negócio; v2 compara dois negócios com o mesmo ponto
   de partida — sem dizer que a comparação é justa (os números mostram).
5. **B8:** v1 falava o disclaimer; v2 é cartela fixa (economiza 15 s de take em cada um dos 66).

---

## Referências

- `docs/DECISOES.md` D35 — o vídeo ensina o mecanismo do indicador, nunca o do produto
- `marketing/estrategia/SERIE_INDICADORES.md` §6 — ritual de 9 blocos, linguagem, banda 520–640
- `.claude/skills/roteiro-video/SKILL.md` §2 — calibração de fala (~120 ppm, teto 130)
- `docs/PRATICAS.md` — contagem de palavras por bloco (`tools/count_indicator_words.py`)
