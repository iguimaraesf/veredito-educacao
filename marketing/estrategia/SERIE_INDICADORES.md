# Série dos Indicadores — plano editorial

Uma explicação em vídeo por indicador fundamentalista. Nasce do modelo de `docs/temp/`
(formato) e do catálogo real do app (conteúdo), e é o plano de produção dos 66 vídeos.

**Status: v1.2 — plano aprovado em 2026-12-10; calibração de fala revisada em 2026-12-12 (D35).** Roteiros escritos: `IND-F3-01-ROE` (v2, reescrito sob D35, 153 palavras / 2:00) e `IND-F3-02-MARGEM-OPERACIONAL` (v2, reescrito sob D35, ~160 palavras / 2:00).
(`../VIDEOS/`), ambos a gravar. A escrita segue **um vídeo por vez, sob pedido** (o lote é de
gravação, não de escrita).**

> `docs/temp/` é **referência de formato**, não fonte canônica: ele usa "XPTO", "screener",
> plano `[a definir]` e exemplos de indicadores que não existem no catálogo. O que vale é
> este arquivo + o guia do catálogo (`../producao/recursos/RITUAIS_INDICADORES_FUNDAMENTALISTAS.md`,
> D27). Os três roteiros de `docs/temp` (liquidez corrente, liquidez seca, ROI/ROIC) são
> matéria-prima a converter, não entregue final.

---

## 1. As cinco decisões que definem a série

| # | Decisão | Consequência prática |
|---|---|---|
| 1 | **Um vídeo por indicador, independente.** Não existe episódio anterior nem próximo | A tela do app tem o link do vídeo em cada indicador; a pessoa chega em qualquer ordem. Retenção vem da playlist, não do cliffhanger |
| 2 | **Vídeo duplo: 5 min (completo) e 2 min (corte)** gravados na mesma sessão | O 2 min serve ao feed vertical; o 5 min serve à playlist e à busca |
| 3 | **Nome do indicador é o do app**, não o do modelo de `docs/temp` | Nada de "ROI", "giro de estoque", "sazonalidade" como título: mapear para o nome da tela (ver §4) |
| 4 | **66 indicadores planejados, gravados em 3 ondas** pelo plano que libera o indicador | Onda 1 = Básico (17) · Onda 2 = Profissional (28) · Onda 3 = Completo (21) |
| 5 | **A série é Trilha A (canal aberto) com função de Trilha B** | Ensina um indicador (aquisição) e entrega o uso na Lista de Ativos (ativação). É a única exceção registrada ao "não misturar trilhas" de D1 — ver §7 |

---

## 2. Exceção registrada à regra da cadeia de ganchos

`ESTRATEGIA_SERIE.md` e `VIDEOS/BACKLOG.md` (§ Cadeia de ganchos) assumem vídeo que promete o
próximo. Esta série **não faz isso**, e a exceção é deliberada:

| | Série de aulas (trilha B) | Série dos indicadores |
|---|---|---|
| Ordem | linear, 0→15 | livre, entrada pelo indicador que a pessoa escolheu |
| Gancho final | promete o próximo vídeo | nomeia **indicadores complementares** ("a liquidez seca também tem vídeo aqui na tela") |
| Continuidade | narrativa | **repetição do ritual** — mesma ordem de blocos em todo vídeo |
| onde mora a série | playlist do curso | playlist por família + link dentro do app |

**Por que a independência ganha aqui:** o gancho prometido só funciona se a pessoa assistir na
ordem publicada, e o produto entrega o vídeo pelo indicador, não pela ordem. Uma promessa de
"próximo episódio" seria cumprida na tela do app — o que transforma o vídeo em entrada de
oferta, contra D23 (o vídeo nunca recomenda) e D29. O que segura o espectador, nesta série, é
**previsibilidade do formato**:
ele sabe onde cada parte está antes de ela chegar. Isso é marca, e é mais barato de gravar.

Consequência a aceitar: o `ESTRATEGIA_SERIE.md` (§ Cliffhanger, § Call-Back) não se aplica aos
vídeos de indicador. Ele continua válido para os demais vídeos da Trilha A. Registrar a
divergência quando a série começar a publicar, para não parecer erro do plano.

---

## 3. O fluxo de 4 passos — versão aprovada

O modelo de `docs/temp` abre todo vídeo situando o indicador no fluxo do app. A versão
canônica, ajustada ao que o produto **tem hoje**:

| Passo | O que é | Status no produto | Pode ser prometido em vídeo? |
|---|---|---|---|
| **1** | Escolher os indicadores fundamentalistas que combinam com a sua meta | existe — a seleção é sua, e a pontuação da Lista de Ativos é ponderada por ela | **Sim — é o passo em destaque em todo vídeo desta série** |
| **2** | Ordenar a Lista de Ativos pelos indicadores escolhidos e montar a lista que você acompanha | existe | Sim |
| **3** | Escolher os indicadores técnicos que disciplinam a entrada e a saída no que você já escolheu — e ver como essa escolha teria se comportado | existe — a tela se chama **Simulação** (`/simulacao`), janela de 1 a 5 anos | Sim, com o limite do próximo bloco |
| **4** | Ver os sinais do dia e operar na corretora, em ~15 minutos | existe | Sim |

> **Como o fluxo é dito em vídeo** (12/12/2026, D35): os nomes desta tabela são nomes do **produto**,
> usados aqui para planejar. Na fala do vídeo, os passos 1 e 2 viram **"você escolhe os indicadores.
> Os ativos aparecem ranqueados por eles."** — sem "Lista de Ativos", sem coluna, sem pontuação.
> O que a pessoa precisa saber para escolher um indicador cabe nessa frase.

### O passo 3 existe — mas é técnico, e o vídeo fundamentalista não pode se apropriar dele

A tela **Simulação** existe no produto hoje: `front /api/backtest/carteira` →
`api POST /backtest/carteira`, janela de **1 a 5 anos** (o banco não guarda mais que isso),
com aportes, taxa de bolsa e IR simulados, extrato movimento a movimento e os indicadores que
acionaram cada ordem. Há também uma variante pública (`/api/publico/backtest`, até 4 ativos)
usada pelo onboarding.

**O limite que o roteiro precisa respeitar:** a simulação é acionada pelos **indicadores
técnicos** escolhidos pelo usuário (`indicadores_tecnicos` no contrato, a seleção gravada em
`/estrategia-tecnica`). O fundamentalista **não entra na máquina de decisão da simulação** —
ele forma a lista de *o quê*; o técnico decide *quando*.

Então, em vídeo desta série:

- pode dizer: "escolha os indicadores técnicos, e a tela **Simulação** mostra como essa
  escolha teria se comportado nos últimos 5 anos";
- **não pode** dizer "testei este indicador em 5 anos", "este indicador acertou" nem
  "backtest do ROE" — isso atribuiria ao indicador fundamentalista um teste que o produto não
  faz com ele;
- nenhum vídeo promete retorno a partir do extrato simulado: o extrato de simulação é
  **hipotético** e o disclaimer se aplica a ele como a qualquer conteúdo.

⚠️ **Divergência doc × código, registrada:** `produto/PRD.md` §4.8 ainda descreve o backtesting
como "backlog — não implementado", e §de roadmap repete "Não será implementado agora". O código
implementa. O PRD é **somente leitura** neste repositório, então a correção é do lado do
`veredito-api`/`veredito-front` e precisa do aval do Ivan. Até corrigido, **o PRD não é fonte
para dizer que não existe** — a fonte é o código, conferido em 2026-12-10.

---

## 4. Nomenclatura: o que `docs/temp` chamou de outra coisa

Regra: **título, ficha na tela e letra do vídeo usam o nome que aparece na tela do app**
(`veredito-front/src/lib/analise/nomesIndicadores.ts`, espelhado no guia D27). O exemplo
didático pode dizer a palavra do dia a dia, mas nunca como nome do indicador.

| Nome em `docs/temp` | Nome no app (canônico) | Situação |
|---|---|---|
| Margem de lucro | **Margem Operacional** · **Margem Bruta** · **Margem Líquida** · **Margem EBITDA** | existe — 4 indicadores, 4 vídeos; a palavra "margem de lucro" só como linguagem |
| Giro de estoque | **Giro do Ativo** | existe — mais amplo que estoque: receita por real de balanço |
| Endividamento | **Dívida sobre Patrimônio** · **Dívida sobre EBITDA** · **Dívida Líquida sobre EBITDA** · **Cobertura de Juros** | existe — 4 vídeos separados |
| ROE | **Retorno sobre Patrimônio Líquido (ROE)** | existe |
| ROIC | **Retorno sobre Capital Investido (ROIC)** | existe |
| P/L (preço pelo lucro) | **Preço sobre Lucro (P/L)** | existe |
| P/VP | **Preço sobre Valor Patrimonial (P/VP)** | existe |
| Dividendos / payout | **Dividend Yield** · **Payout Ratio** | existe |
| Liquidez corrente | **Liquidez Corrente** | existe — nota: mora na família **Endividamento e Solvência**, não em "Liquidez" |
| Liquidez seca | **Liquidez Seca** | idem |
| Crescimento de receita | **Crescimento da Receita** | existe |
| Receita recorrente | **Previsibilidade de Lucro** · **Regularidade no Intervalo de Dividendos** | aproximação — o app não mede "assinatura recorrente"; o exemplo didático serve a esses dois indicadores |
| Sazonalidade | **Previsibilidade de Lucro** · **Amplitude Anual** | aproximação — não existe indicador de sazonalidade |
| Capital parado / estoque obsoleto | **Giro do Ativo** · **Qualidade do Lucro** | aproximação |
| **ROI** | **não existe** | o catálogo tem ROE, ROIC, ROA e FCF Yield. O roteiro de `docs/temp/02-roi-roic.md` deve ser **refundido no vídeo do ROIC**, usando o ROI apenas como escada de linguagem ("o retorno que você acha que teve") |

**Indicador que não existe no catálogo não vira vídeo desta série.** Se o conceito vale
(ex.: sazonalidade), ele entra como vídeo da Trilha A fora da série, marcado como conceito —
nunca como filtro do app.

---

## 5. As oito metas — o eixo que organiza os vídeos

O modelo de `docs/temp` pede "quais metas atende e quais NÃO atende" na ficha de todo vídeo.
As metas do espectador são fixadas aqui, e cada família responde a uma:

| # | Meta do espectador | Família no app | O que a família **não** entrega |
|---|---|---|---|
| M1 | Defender-se de crises | Endividamento e Solvência | não diz se o negócio é bom nem se o preço é justo |
| M2 | Ter empresas de qualidade | Rentabilidade | não protege de queda de mercado (é M1 quem faz isso) |
| M3 | Renda mensal / recorrente | Dividendos | não mede crescimento nem qualidade da operação |
| M4 | Preço justo (pagar pouco pelo que leva) | Valuation | não diz se a empresa é boa — só se está cara |
| M5 | Crescimento | Crescimento (dentro de Rentabilidade) | não mede risco de dívida |
| M6 | Especular com disciplina (momento de entrar/sair) | **não é fundamentalista** — é a família técnica, e o passo 3 do fluxo | o fundamentalista decide *o quê*, nunca *quando* |
| M7 | Exposição ao dólar / proteção contra inflação | **nenhuma família do catálogo mede isso hoje** | `[A CONFIRMAR]` — só BDR/ativo estrangeiro no app; não prometer em vídeo |
| M8 | Alinhamento com valores pessoais | **nenhuma** — é critério do usuário (D29) | o app não tem indicador de ESG, setor ou causa; o vídeo diz isso explicitamente quando a pergunta aparecer |

**M7 e M8 ficam sem vídeo.** Elas existem como objetivo do espectador, mas o produto não tem
indicador que as atenda; fabricar conteúdo para elas seria prometer o que o app não faz.

---

## 6. O ritual — estrutura fixa dos 9 blocos

A mesma ordem em todo vídeo, sempre. Previsibilidade é o que torna a gravação barata para o
Ivan e o que vira marca para quem assiste.

| # | Bloco | Função (uma frase) | 5 min | 2 min |
|---|---|---|--:|--:|
| 1 | **Gancho** | Uma pergunta do dia a dia que o indicador responde | 0:15 | 0:10 |
| 2 | **Recap do passo** | Situa o indicador no passo 1 do fluxo (§3) | 0:15 | — corta |
| 3 | **Ficha** | Nome + família + plano + fórmula em linguagem simples + metas ✔/✘ | 0:45 | 0:25 |
| 4 | **O que responde** | A pergunta única do indicador, e o que ele não responde | 0:25 | 0:20 |
| 5 | **Exemplo** | **Dois micro-negócios comparáveis** (mesmo ponto de partida, gestão diferente), com números redondos na tela | 1:15 | 0:30 |
| 6 | **Como aparece na tela** | A lista de ativos ranqueada pelo indicador escolhido, e a posição de cada um: **abaixo / mediana / acima** | 0:20 | — funde no exemplo |
| 7 | **Quando engana** | O número que maquia (dívida, contabilidade, um ano bom) + por que um indicador sozinho não basta | 0:50 | 0:10 |
| 8 | **Aviso** | "conteúdo educativo, não recomendação de investimento" | 0:10 | texto na tela |
| 9 | **Fechamento** | Uma frase + **indicadores complementares** pelo nome + playlist | 0:50 | 0:20 |
| | | **Total (soma dos blocos)** | **5:05** | **1:55** |

**Regra de corte do 2 min:** perde recap (2), régua (6) e detalhamento das falhas
(7). Nunca cortar gancho (1), ficha+fórmula (3), exemplo (5) e fechamento (9).

> **Correção de 10/12/2026:** o total publicado (~5:05 / ~2:00) não é soma de bloco — soma de bloco
> é o nominal que o roteiro precisa bater; a publicação fecha um pouco acima com pausas e cartaz, e
> isso é tolerância de edição.
>
> **Correção de 12/12/2026 (D35):** os tempos por bloco passaram a ser derivados das **palavras do
> bloco ÷ ~120 ppm** (a taxa real medida na locução), arredondados a múltiplos de 5 s, e não mais
> distribuídos de cima para baixo. O que mudou: bloco 4 (0:40 → 0:25, a pergunta única não precisa de
> 40 s), bloco 5 (1:05 → 1:15, é onde o exemplo carrega os números) e bloco 9 (0:25 → 0:50 — 25 s para
> três indicadores + fecho forçava o nome deles a ser lido em cima da fala). Conferir no primeiro
> roteiro reescrito: `../VIDEOS/IND-F3-01-ROE/ROTEIRO.md`, seção *Timing*.

### Calibração de fala (régua obrigatória, desde 11/12)

- **Banda da série (recalibrada em 12/12/2026): 520–640 palavras faladas.** Duas taxas, e a
  confusão entre elas é o que fez o primeiro roteiro parecer estourado:

  | Taxa | O que é | O que mede |
  |---|---|---|
  | **150 ppm** | leitura corrida, sem pausa | texto puro — régua de escrita |
  | **≈120 ppm** | **locução real gravada**: respiração, cartela segurando o lettering, infográfico deixando o número ser lido | o tempo que o vídeo tem na publicação |

  O `IND-F3-01-ROE` v1 media **749 palavras** e fechou **6:15 na leitura real** (≈119 ppm). A banda
  antiga (720–790 a 150 ppm) estava certa no papel e errada no estúdio. A banda nova — **520–640
  palavras** ≈ **4:20–5:20 reais** — é a que o roteiro precisa bater.
- **Medir por bloco, antes de escrever o texto corrido:** escrever as falas do bloco, contar as
  palavras, converter e conferir contra o **tempo nominal do bloco**. Quem escreve o texto corrido no
  fim e só então mede o total descobre o estouro tarde demais.
- **Bloco acima do nominal fecha com uma linha que só o lettering diz** (a cartela existe, a fala
  sai). A ordem de corte é declarada no roteiro, e o que nunca sai é a **função** do bloco.
- **Modelo de referência:** `IND-F3-01-ROE` v2 (**578 palavras faladas**, nominal **5:05**), com a
  contagem por bloco na tabela de *Timing* do roteiro — é o modelo a copiar. O v1 do mesmo vídeo
  (**749 palavras**, nominal 5:00 na tabela, **6:15 na leitura real**) é o contra-exemplo: texto bom,
  duração errada.
- **Densidade por bloco** (o que a banda distribui): exemplo (5) e ficha (3) levam ~45% das palavras;
  gancho (1), régua (6) e aviso (8) somam menos de 15%. Bloco curto tem **uma** ideia, não três.

### Fixos obrigatórios da ficha (bloco 3)

| Campo | De onde vem |
|---|---|
| Nome | `nomesIndicadores.ts` (a tela) — ver §4 |
| Família | a que a tela mostra (as 9 famílias do guia D27) |
| Plano | Básico / Profissional / Completo — `veredito-api/.../auth/plano.py`. **Sempre dizer o plano**: é a fronteira do vídeo com o produto, e dizer o plano não é oferta |
| Fórmula | em linguagem simples, **com o nome contábil ao lado em letra menor** |
| Metas ✔/✘ | da tabela §5 — o ✘ é tão importante quanto o ✔ |
| Régua | **"abaixo / mediana / acima"** — a régua é o que aparece na tela, sem dizer contra o quê ela compara (ver §6.1); só cite número absoluto quando o indicador tem escala própria (Payout, Altman, Notas 0-100) |

### 6.1 Termos que não entram na fala (segredo do produto)

Registrado em 12/12/2026 (D35). O que o app calcula **depois** do indicador — como o valor vira
direção, como a convicção é medida, contra quem o ativo é comparado, como o macro entra no
conjunto — **não é conteúdo de vídeo educativo**. Ensinar o mecanismo do indicador é a série;
ensinar o mecanismo do produto não é.

| Não dizer | Motivo | Dizer no lugar |
|---|---|---|
| **convicção** | é cálculo interno (evidência do dado) | omitir — nem o termo, nem o conceito |
| **direção** (do indicador) | é transformação interna do valor | omitir; falar **alto / baixo** do indicador, não do ativo |
| **pares** · **pares de mercado** · a cadeia bolsa→tipo→indústria→setor · "compara com a indústria", "depois com o setor", "com todos os ativos do Brasil" | revela o critério de comparação do app | régua falada: **"abaixo / mediana / acima"**; mostra a **lista ranqueada** sem dizer como ela foi ordenada por dentro |
| **macroeconomia** · **índices macro** · avaliação conjunta | é camada de decisão do produto | omitir; "cada indicador responde uma pergunta" |
| **"sem dado ≠ zero"** (abstenção) | é comportamento interno do indicador | omitir do vídeo |
| **"Lista de Ativos"** como lugar onde o indicador "entra" | conceitualmente errado | **"você escolhe os indicadores. Os ativos aparecem ranqueados por eles."** |
| **"irmãos"** do indicador | tom de produto | **"indicadores complementares"** |
| **screener** | termo inglês do app | "a tela" · "os ativos ranqueados" |
| **"sem número mágico"** | corrigir crença não é função da série | omitir — a régua resolve sem dizer isso |

**Onde a dúvida do espectador é respondida:** "contra o quê?", "quanto vale?", "com o quê
combina?" — a resposta está no app (planos pagos), não no vídeo. O bloco 9 leva a pessoa até lá.

### 6.2 Postura editorial da série

- **Público:** quem sempre teve medo de renda variável pela complexidade aparente. A função da
  série é **simplificar o complexo** — não exibir domínio técnico.
- **Fórmula na tela, tradução na fala.** `LUCRO DO ANO ÷ PATRIMÔNIO LÍQUIDO` aparece grande no
  infográfico; a fala diz "o lucro do ano dividido pelo dinheiro dos donos que está na empresa".
  O nome contábil existe **na tela**, não como vocabulário exigido do espectador.
- **Todo termo técnico do nome do indicador é definido na fala, uma linha, em linguagem comum**
  (ex.: "patrimônio líquido é quanto os donos colocaram, mais o lucro que foi ficando lá dentro").
  Definir não é economês; usar o termo sem definir é.
- **Fluidez acima de completude:** nenhuma pausa explicativa longa entre blocos. Se uma linha não
  cabe no tempo do bloco, ela sai do áudio e entra no lettering. O espectador não pode ter de
  voltar o vídeo para acompanhar.
- **Comparação se mostra, não se defende:** números redondos na tela. Nunca dizer "a comparação é
  justa", "compare sempre com" — o espectador conclui pelos números.
- **Números do exemplo são de personagens inventados.** Nunca calcular quanto o espectador
  renderia.

### Convenções de linguagem (não negociáveis)

- **favorável / desfavorável** — nunca compra/venda (regra inviolável 1 do `CLAUDE.md`).
- **indicador alto / baixo**, **ativo ranqueado** — nunca "direção do ativo", nunca "o indicador
  aponta compra".
- Menção ao app **uma vez**, no bloco 9, como onde ver o sinal — nunca como oferta.
- Nenhum número de retorno prometido, nenhum ativo real como oportunidade, nenhum preço.
- Exemplo de ativo nominal só dentro da zona cinzenta da linha editorial (§3), como exemplo
  de leitura, com aviso explícito.
- **Concorrente pode aparecer só como causa** (de mudança de custo ou preço), nunca como grupo de
  comparação — e o grupo de comparação não é nomeado (§6.1).
- **O bloco 5 compara dois negócios diferentes, nunca o mesmo negócio em dois anos.** Ver a regra de
  comparabilidade no §4 do `../producao/recursos/BANCO_EXEMPLOS_MICRONEGOCIOS.md`. Mudança de preço de
  mercado (commodity, fornecedor, concorrente que chega) **sai do bloco 5 e vai ao bloco 7**.
- **Cartela recorrente do bloco 5:** `MEDE O RETORNO · NÃO O MOTIVO` (retornos),
  `MEDE A FATIA · NÃO O MOTIVO` (margens) — a mesma ideia em toda a série. O caso desfavorável admite
  **duas leituras** na fala: um ano ruim **ou** donos ainda aprendendo o negócio; o indicador não
  distingue as duas, e o vídeo diz isso.
- **Bloco 2:** dizer que **você escolhe os indicadores** e os ativos aparecem ranqueados por eles.
  O subtexto "nem todo indicador serve todo objetivo" não é falado em voz alta.
- **Bloco 9:** "um indicador sozinho nunca conta a história inteira" + os complementares pelo nome
  da tela.

---

## 7. Onde a série vive — Trilha A com função de Trilha B

As duas trilhas do repositório (D1) não se misturam. Esta série é a **única exceção
registrada**, e a exceção é estreita:

| | O que a série **é** | O que ela **não** é |
|---|---|---|
| Funil | topo/meio: aquisição de inscrito | fundo: não é o curso que ativa o assinante |
| Acesso | público, sem login | não substitui as aulas 6–10 do curso |
| Numberação | pasta própria `VIDEOS/IND-F*` (ver backlog) | não consome os números `01..16` das trilhas existentes |
| Entrega | YouTube + playlist por família + link na tela do app | não é material de aula (não tem CH, não tem Bloom, não tem avaliação) |

> **Refinamento de 2026-12-20 (D37):** a unidade do canal passou a ser a **sessão** — hoje
> `Escolha de Carteira — fundamentalistas`, que contém a série inteira. A família continua sendo a
> **ordem interna** da sessão e a base do layout de thumbnail. Identidade, sessões e passo a passo
> de abertura do canal: `../producao/GUIA_CRIACAO_CANAL.md`.

**O que a série entrega que a Trilha B não entrega:** o indicador **escolhido pela pessoa**.
A Trilha B ensina a usar a tela; esta série ensina a escolher **o que** a tela vai medir. Por
isso os dois públicos se cruzam sem se substituírem, e é o motivo de a série estar em
`estrategia/` (decisão editorial) e não em `plano-de-aulas/` (design de aprendizagem).

Consequência para o roteiro: a série **não** pode assumir que a pessoa viu alguma aula, e o
curso **não** pode assumir que a pessoa viu o vídeo do indicador. Cada texto se basta.

---

## 8. Como se produz (fluxo enxuto)

| Etapa | O que fazer | Ferramenta |
|---|---|---|
| 1 | Fechar o verbete do indicador no guia (Plano, Família, Pegadinha) | `../producao/recursos/RITUAIS_INDICADORES_FUNDAMENTALISTAS.md` |
| 2 | Escolher o tipo (A–F) e o micro-negócio do bloco 5 | `../producao/recursos/BANCO_EXEMPLOS_MICRONEGOCIOS.md` |
| 3 | Conferir a linha editorial antes de escrever | `LINHA_EDITORIAL.md` + gancho contra `../../pesquisa/concorrentes/README.md` |
| 4 | Escrever os roteiros de 5 min e 2 min no formato de 2 colunas | skill `roteiro-video` |
| 5 | Gravar **os dois na mesma sessão** (o 2 min é corte do 5 min, não nova gravação) | `../producao/GUIA_EDICAO.md` |
| 6 | Gerar as imagens do vídeo e processar a exportação | prompt base `PROMPT_BASE_NIGHTCAFE.md` + skill `SKILL_NIGHTCAFE_IMAGES.md` (`../../docs/`) → `VIDEOS/{IND-CODE}/data/*.png` + `IMAGENS.md` |
| 7 | Thumbnail no padrão da família + título e descrição SEO | `SEO_E_METADADOS.md` + skill `metadados-youtube` |
| 8 | Publicar e registrar o status no backlog | `../VIDEOS/BACKLOG_INDICADORES.md` |

**Regra de gravação em lote:** gravar por família, não por ordem de publicação. Uma sessão por
família fecha de 3 a 8 indicadores seguidos, cada um com os dois cortes — é o que faz 66 vídeos
serem viáveis. A ordem de publicação é decidida depois, a partir do backlog.

**Thumbnail:** um layout por família (9 layouts), com o nome do indicador no centro. Não fazer
66 artes únicas.

---

## 9. O que a série mede

Conforme `KPIS.md` e a regra inviolável 9 do `CLAUDE.md` — métricas de compreensão e uso,
**nunca o lucro do usuário**:

| Métrica | O que significa | Por que esta série |
|---|---|---|
| Retenção aos 30 s | o gancho do bloco 1 está funcionando | 66 vídeos expõem o padrão do gancho, um por indicador |
| Retenção no bloco 5 | o exemplo é compreensível | é a hipótese central do banco de micro-negócios |
| Vídeos por sessão na playlist | a série segura sem cliffhanger | é a aposta feita em §2; se cair, a exceção é revisada |
| Busca por nome do indicador | a pessoa procura o nome do app | valida a decisão 3 (nomenclatura) |
| Cadastro de indicador escolhido no app | conversão em uso real | função de ativação da série |

**Não medir:** lucro, retorno ou "acertos" dos assinantes. Não existe métrica desta série que
possa ser lida como promessa de resultado.
