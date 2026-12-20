# CHECKLIST — IND-F3-02 · Margem Operacional

Acompanha `ROTEIRO.md` (ritual de 9 blocos). Workflow geral: `../../producao/GUIA_EDICAO.md`.
Formato da série: `../../estrategia/SERIE_INDICADORES.md` §6 e §8.

**Gravação:** segunda da família **Rentabilidade** (F3). Pela regra de lote, gravar na mesma sessão
com `IND-F3-01-ROE`, `IND-F3-03-MARGEM-BRUTA` e `IND-F3-04-MARGEM-LIQUIDA` — **quando os roteiros
desses estiverem escritos** (a escrita é um por vez; o lote é da gravação). Cada take rende o vídeo
de 5:10 e o corte de 1:45. **Gravar B3, B6 e B8 em sequência corrida** — são os blocos de formato fixo, e
gravá-los juntos economiza retrabalho nos 66.

---

## ⚠️ NÃO PRODUZIR (cartelas aposentadas por D35)

Antes de gravar, verifique que o roteiro **não contém** estas cartelas (registradas em `docs/DECISOES.md`,
D35). Se encontrar, é regressão e deve ser corrigida:

| Cartela aposentada | Para que substituir |
|---|---|
| `SEM NÚMERO MÁGICO` | O vídeo não fala sobre números mágicos |
| `INDÚSTRIA → SETOR → BOLSA` | A régua diz apenas `ABAIXO · MEDIANA · ACIMA` |
| `PARES ≠ CONCORRENTES` | Pares são empresa parecida, concorrente é causa de mudança de preço |
| `SEM DADO ≠ ZERO` | Nenhuma menção a abstenção |
| `CONVICÇÃO = EVIDÊNCIA` | Convicção removida inteiramente |
| `LISTA DE ATIVOS` | Usar "na tela do app", "coluna que você escolheu" |

---

## ANTES DE GRAVAR

**Equipamento**
- [ ] OBS cena "Câmera" testada · headset em −6 dB · 1920×1080
- [ ] Iluminação, fundo limpo, porta fechada, celular no silencioso

**Conteúdo**
- [ ] Li o texto corrido uma vez em voz alta
- [ ] Sei os 9 blocos e em qual bloco entra a armadilha (anunciada no B1, entregue no B7)
- [ ] Ficha conferida contra o app: nome `Margem Operacional`
      (`veredito-front/src/lib/analise/nomesIndicadores.ts`) · família Rentabilidade ·
      plano **Básico** (`veredito-api/.../auth/plano.py`)
- [ ] Infográficos prontos (lista abaixo) — a **escada das margens** é a peça nova deste vídeo
- [ ] **Exemplo exclusivo:** o **bolo de pote na faculdade** entra no §4 do
      `BANCO_EXEMPLOS_MICRONEGOCIOS.md` com os números deste vídeo
      (venda 12.000 e operar 3.600 **iguais nos dois** · Duda produto 4.800 → **30%** ·
      Léo produto 6.000 → **20%** · armadilha no B7: 4.800 → 3.600 → **40%** + `EMPRESTADA ≠ RENTÁVEL`)
- [ ] **Teste de 4 perguntas aplicado** (ver §5 do `.claude/skills/roteiro-video/SKILL.md`):
      1. O indicador responde uma pergunta ou recomenda ativo?
      2. A fala entende o que o número **mede**, não o que ele **diz sobre investimento**?
      3. O app é mencionado uma única vez, como referência?
      4. Nenhuma cartela aposentada (ver tabela acima)?

**Infográficos necessários**
- [ ] B2: lettering `VOCÊ ESCOLHE · OS ATIVOS SE RANQUEIAM` e `ANTES DO PREÇO · ANTES DO GRÁFICO`
      (sem tela do app)
- [ ] B3: ficha em três entradas (nome → família/plano → `(RECEITA − CUSTO − DESPESA) ÷ RECEITA`)
- [ ] B3: linha de metas `✔ atividade principal dá dinheiro` / `✘ dívida · ✘ imposto · ✘ preço justo`
- [ ] B4: barra dos R$ 100 em **quatro estados** (100 → bruta → operacional → líquida)
- [ ] B5: **arte em dois lados** — Duda e Léo lado a lado, `VENDA R$ 12.000` e `OPERAR R$ 3.600` no
      topo (comuns aos dois), `4.800 → 3.600 ÷ 12.000 = 30%` de um lado e
      `6.000 → 2.400 ÷ 12.000 = 20%` do outro
- [ ] B5: cartelas `MESMA VENDA · MESMO PREÇO` e `MEDE A FATIA · NÃO O MOTIVO`
- [ ] B6: régua `abaixo · mediana · acima` apenas (sem "indústria", "pares", convicção, abstenção)
- [ ] B7: cartela `PREÇO DO MUNDO ≠ EFICIÊNCIA` + `4.800 → 3.600 · MARGEM 30% → 40%`
      + `EMPRESTADA ≠ RENTÁVEL` (apenas como cartela, sem fala)

---

## OS 9 BLOCOS

| # | Bloco | Duração | Takes | Ideia-chave | ✓ |
|---|---|---:|---:|---|---|
| B1 | Gancho | 15 s | 2–3 | "Quantos dos R$ 15 sobram na cozinha?" | [ ] |
| B2 | Você escolhe | 20 s | 2 | Um indicador responde uma pergunta | [ ] |
| B3 | Ficha | 45 s | 2 | Nome · família · Básico · a conta | [ ] |
| B4 | A escada | 50 s | 2 | Bruta → operacional → líquida | [ ] |
| B5 | Exemplo | 75 s | 3 | Duda 30% × Léo 20%: mesma venda | [ ] |
| B6 | A régua | 25 s | 2 | Apenas posição: abaixo / mediana / acima | [ ] |
| B7 | Quando engana | 50 s | 2 | Commodities + Duda a 40% | [ ] |
| B8 | Aviso | 10 s | 1 | Cartela fixa `EDUCAÇÃO · NÃO RECOMENDAÇÃO` | [ ] |
| B9 | Fechamento | 30 s | 2 | Complementares + app | [ ] |

**Atenção nos blocos difíceis**

- **B1** anuncia a armadilha (margem que sobe sozinha). O B7 entrega exatamente isso. Se não
  entregar, o gancho não foi cumprido — clickbait.
- **B4** é o bloco mais valioso da família: ele é o que faz os três vídeos seguintes de margem
  parecerem uma série e não três vídeos soltos. A barra dos R$ 100 anda em quatro estados, **sem
  voltar atrás**.
- **B5** a comparação é **entre dois negócios diferentes, não entre dois anos do mesmo negócio**.
  Duda e Léo começam iguais: a mesma venda, o mesmo preço do pote, as mesmas despesas de operar.
  Se ao gravar você trocar "o Léo compra assim" por "no ano seguinte o ingrediente subiu", o exemplo
  passa a medir calendário e não gestão — e a armadilha do B7 perde o chão. E não defender nenhum
  dos dois: descrever **método de compra**, nunca caráter (regra inviolável 5).
- **B6** não fala "pares", nem convicção, nem abstenção. A régua é apenas posição visual.
- **B7** fala de petróleo, minério, soja e carne **como setores**, sem nomear ativo. Não existe
  "a petrolífera está cara/barata" neste vídeo. É aqui — e só aqui — que o preço do insumo muda.
- **B9** não prometer próximo vídeo (D32 §1). Nomear os **complementares** (Margem Bruta, Líquida, EBITDA)
  pelo nome que aparece na tela do app.

---

## APÓS GRAVAR

- [ ] Assisti os 9 blocos — áudio audível, luz OK
- [ ] B1 e B7 fecham a mesma promessa (a margem que sobe sem explicação)
- [ ] Nenhum número soou como projeção para o espectador
- [ ] A escada do B4 não foi gravada como "quanto mais em cima melhor"
- [ ] **B5 gravado como comparação entre dois negócios** (Duda × Léo), não entre dois anos: se saiu
      "no ano seguinte", refazer o take
- [ ] O corte de 1:45 foi marcado na timeline (perde B2 e parte do B6; B8 vira cartela; a linha
      de comparabilidade falada sai e `MESMA VENDA · MESMO PREÇO` fica na tela)

**Edição** → detalhe em `NOTAS_EDICAO.md`
- [ ] 9 blocos na ordem, cortes secos
- [ ] Lettering conforme a coluna Vídeo do roteiro
- [ ] A barra dos R$ 100 é **um arte só**, construído em quatro estados
- [ ] Export 1080p MP4 · versão 5:10 e versão 1:45

---

## PRÉ-PUBLICAÇÃO

- [ ] Duração 4:50–5:20 (alvo 5:10) · corte 1:40–1:55 (alvo 1:45)
- [ ] Título: **Margem Operacional: o que sobra antes de juros e impostos** (55 car.)
- [ ] Thumbnail: `O QUE SOBRA` (11 car.), padrão da família Rentabilidade
- [ ] Descrição colada do `ROTEIRO.md` § Metadados, com disclaimer e timestamps
- [ ] Tags preenchidas · legenda revisada (Margem Operacional, margem bruta, margem líquida, EBITDA)
- [ ] Link da playlist Rentabilidade na descrição
- [ ] Passou na "Verificação antes de gravar" do `ROTEIRO.md`
- [ ] `[A CONFIRMAR]` pendente: a tela do app já tem o link do vídeo por indicador? Se não, o
      B9 aponta para a playlist — ver D32

---

## PUBLICAÇÃO E DEPOIS

- [ ] Registrar no §4 do `BANCO_EXEMPLOS_MICRONEGOCIOS.md` que o **bolo de pote foi consumido pela
      Margem Operacional**, com os números
- [ ] Atualizar `../BACKLOG_INDICADORES.md`: linha 2 → roteiro ✅ / gravado / publicado, e a
      contagem da onda 1
- [ ] Comentário fixado: as 3 perguntas de autoavaliação (abaixo), sem link de oferta
- [ ] Responder comentários em 24 h. **Cuidado:** vão perguntar "qual margem é boa?".
      Responder sobre o método (posição, onde encolhe, commodity), nunca dar um corte numérico
- [ ] Medir: retenção aos 30 s (B1), retenção no B5, vídeos por sessão na playlist

---

## Autoavaliação (3 perguntas, para o comentário fixado)

1. A margem operacional é calculada antes de quais duas coisas — e por que isso importa?
2. Por que 3% de um supermercado e 30% de um software podem ser ambos normais?
3. O que a diferença entre margem bruta alta e margem líquida baixa costuma indicar?