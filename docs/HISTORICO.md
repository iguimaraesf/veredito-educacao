# Histórico — Veredito Educacao (Conteúdo e Marketing)

Linha do tempo do projeto. Entrada mais recente no topo.

> **Como manter:** a skill `end-day-closure` escreve aqui ao fim de cada dia de
> trabalho, e `start-day-briefing` le este arquivo para montar a abertura do dia.
> Detalhe de cada sessão fica em `meetings/AAAA-MM-DD_session.md`.
> Status corrente resumido fica em `docs/PRD.md` (secao Status Atual).

---

## 2026-12-11 - sessão: cinco correções editoriais nos dois roteiros escritos (Ivan)

- **Correções pedidas e aplicadas** em `IND-F3-01-ROE` e `IND-F3-02-MARGEM-OPERACIONAL`:
  1. **B2 diz o que o indicador define.** A escolha dos indicadores **define as tuas prioridades**
     ("o que a sua tela olha, e o que deixa de lado"). O subtexto "nem todo indicador serve todo
     objetivo" ficou como **não-dizer** anotado no roteiro: não é falado.
  2. **"Rendeu"**, não "rendiu" (roteiro do ROE e banco de exemplos).
  3. **Caso de desempenho ruim admite duas leituras:** um ano ruim **ou** os donos ainda aprendendo
     o negócio e pagando caro por esse aprendizado. O indicador não distingue as duas, e o vídeo diz
     isso. Cartela recorrente criada no bloco 5: `MEDE O RETORNO · NÃO O MOTIVO` (ROE) /
     `MEDE A FATIA · NÃO O MOTIVO` (Margem Operacional).
  4. **"Comparação contra os pares" definida no bloco 6:** pares **não são concorrentes** — são
     empresas parecidas, de estrutura de custo parecida (a régua do app: mesma bolsa → mesmo tipo de
     ativo → mesma indústria → setor). Cartela fixa `PARES ≠ CONCORRENTES`.
  5. **A comparação boa × ruim passa a ser entre dois negócios diferentes, nunca o mesmo negócio em
     dois anos** (regra do Ivan). Ver abaixo.
- **Regra de comparabilidade (a mudança estrutural da sessão):** os dois casos do bloco 5 são **dois
  negócios diferentes com o mesmo ponto de partida** — a mesma máquina, o mesmo capital, a mesma venda,
  os mesmos custos de operar; o que muda é a **gestão**. Comparar o mesmo negócio em dois anos não
  serve: aí a variável passa a ser o **ano**, e o indicador sairia medindo calendário. Consequência de
  escrita: **mudança de preço de mercado (commodity, fornecedor, concorrente que chega) sai do bloco 5
  e passa ao bloco 7**, falada como mercado. Bloco 5 compara gestão; bloco 7 compara sorte de preço.
  Registrada em `BANCO_EXEMPLOS_MICRONEGOCIOS.md` §4.
- **Exemplos reescritos em dupla:**
  - **ROE:** Ana e Beto, mesma impressora 3D, mesmos R$ 4.000 dos donos. Ana organiza a venda antes de
    comprar → lucro R$ 1.400 → **35%**; Beto compra primeiro, anúncio que não converte → lucro R$ 200
    → **5%**. A armadilha passa a ser **a mesma Ana, no mesmo ano**: R$ 1.000 do bolso + R$ 3.000 do
    banco, entra o juro de R$ 400, lucro vai a R$ 1.000 e o ROE sobe a **100%** (`1.000 ÷ 1.000`). A
    conta falsa (1.400 ÷ 1.000 = 140%) está nomeada no roteiro como a aritmética a evitar. O aviso
    "1 ano não é tendência" deixou de ser falado e virou **cartela muda** no B7 — falá-lo reintroduziria
    "ano" como variável.
  - **Margem Operacional:** Duda e Léo, a mesma cozinha e o mesmo bolo de pote. Venda R$ 12.000
    (800 × R$ 15) e operar R$ 3.600 **iguais nos dois**. Duda compra o mês no atacado → produto R$ 4.800
    → **30%**; Léo compra aos poucos no mercado do bairro → produto R$ 6.000 → **20%**. O caso 10%
    (concorrente no portão + fornecedor) **sai do bloco 5**; o caso 30% → 40% do cacau sobrevive **só no
    B7**, como armadilha de preço, com `EMPRESTADA ≠ RENTÁVEL` como cartela muda.
- **Calibração de fala medida bloco a bloco** (nova régua da série): medir as falas de cada bloco
  (palavras → segundos a 150 ppm) contra o tempo nominal **antes** de escrever o texto corrido; bloco
  acima do nominal é fechado por uma linha que **só o lettering diz**. Banda da série: **720–790
  palavras**. ROE: 749 palavras ≈ 5:00 · Margem Operacional: 754 palavras ≈ 5:01.
- **Também atualizado:** `CHECKLIST.md` e `NOTAS_EDICAO.md` dos dois vídeos (arte do B5 em dois lados,
  novas cartelas, avisos de bloco, verificação "se saiu 'no ano seguinte', refazer o take");
  `BANCO_EXEMPLOS_MICRONEGOCIOS.md` §4 (linhas ROE e Margem Operacional + regra de comparabilidade).
- **Correção retrospectiva:** a entrada de 10/12 abaixo registrava a armadilha do ROE como
  "R$ 1.000 → **140%**"; o valor correto do roteiro atual é **100%** (o juro de R$ 400 sai do lucro
  antes da divisão). Mantido o texto original com a nota, para não reescrever o que aconteceu na sessão.
- **Não verificado:** nada gravado nem publicado; os números seguem inventados (negócio hipotético);
  pendências P23/P24, preço do checkout (D11 vs. edição local não commitada em `produto/PRD.md`) e
  thumbnail por família continuam as mesmas.

---

## 2026-12-10 - sessão: plano da Série dos Indicadores (66 vídeos)

- **Entregue (plano, nenhum roteiro escrito):**
  - `marketing/estrategia/SERIE_INDICADORES.md` — plano editorial da série: as 5 decisões, o
    fluxo de 4 passos corrigido contra o produto, a tabela de nomenclatura (`docs/temp` → nomes
    do app), as 8 metas do espectador, o **ritual de 9 blocos** com tempo por bloco (5:05) e o
    corte de 2:00, produção em lote por família e as métricas da série.
  - `marketing/VIDEOS/BACKLOG_INDICADORES.md` — os 66 vídeos em **3 ondas pelo plano**
    (Básico 17 / Profissional 28 / Completo 21 = o que o `plano.py` libera), com família, meta,
    exemplo recomendado e convenção de pasta `VIDEOS/IND-F<família>-<nn>-<NOME>/`.
  - `marketing/producao/recursos/BANCO_EXEMPLOS_MICRONEGOCIOS.md` — banco de exemplos do bloco 5,
    agora organizado por **6 tipos de negócio (A–F)** e 9 categorias de profissão, com
    **motorista de aplicativo (carro, moto, caminhão, agregado/FRAC)** e **marido de aluguel /
    reparo residencial** mapeados indicador por indicador, incluindo os **limites** de cada
    categoria (motorista não serve para Liquidez Seca; marido de aluguel não serve para Giro do
    Ativo nem CAPEX).
- **Decisão registrada (D32):** vídeo **independente** por indicador (o app entrega o vídeo pelo
  indicador, não pela ordem) — exceção explícita à cadeia de ganchos de `ESTRATEGIA_SERIE.md`;
  nomenclatura sempre do app (ROI → **ROIC**, giro de estoque → **Giro do Ativo**, sazonalidade →
  Previsibilidade de Lucro); Liquidez Corrente/Seca reposicionadas na família **Endividamento e
  Solvência**; o passo 3 **pode** apontar para a tela **Simulação**, mas nenhum vídeo fundamentalista
  diz "testei este indicador em 5 anos" — a simulação é acionada pela seleção técnica (D32 §4);
  M7 (dólar/inflação) e M8 (valores pessoais) ficam **sem vídeo**; `docs/temp/` passa a referência
  não-canônica.
- **Atualizados:** `marketing/VIDEOS/BACKLOG.md` (série fora da numeração 01–16, checklist
  próprio para `IND-*`), `marketing/estrategia/README.md` (exceção estreita a D1),
  `marketing/producao/recursos/README.md` (guia Rituais e banco marcados como internos, não
  material de publicação), skill `roteiro-video` (exceção do ritual nos vídeos `IND-*`).
- **Correções ao validar as contagens e o passo 3:** as ondas ficaram **Básico 17 / Profissional 28 /
  Completo 21** — iguais a `PLANO_MINIMO_POR_INDICADOR_FUNDAMENTALISTA` em `plano.py`. A única
  divergência é o **CAGR de 3 anos** (D28 · P23, em aberto por decisão do Ivan): o verbete do guia diz
  Profissional, o código e a ficha rápida dizem Completo, e o backlog coloca o vídeo na onda 3 porque é
  o que a tela libera. O passo 3 do fluxo **tem** simulação no produto (`/simulacao`,
  `/api/backtest/carteira`, janela 1–5 anos); o que não existe é simulação de indicador
  fundamentalista — ela é acionada pela seleção técnica, e o vídeo não pode dizer "testei este
  indicador em 5 anos".
- **Achados reportados (D32 §8, nada corrigido aqui):** `produto/PRD.md` §4.8 ainda marca o backtesting
  como backlog quando o código implementa; e a §4.6 passou a dizer Básico R$ 49,90 / Profissional
  R$ 79,90 / Completo R$ 89,90, divergindo dos R$ 19,90 sobre os quais `docs/BUSINESS_CASE.md` e D11
  constroem a conta de caixa.
- **Pendências abertas antes do primeiro roteiro:** nome exato dos planos na tela (D27/D28, P23 e
  P24); se a tela do app já tem o link do vídeo por indicador (premissa da D32 — se não, é
  pendência do `veredito-front`); preço vigente no checkout (PRD × BUSINESS_CASE); thumbnail
  padronizada por família; disposition de `docs/temp/` e de `marketing/producao/recursos/chk.txt`.
- Motivo: o modelo que o Ivan trouxe em `docs/temp` era de formato, não de catálogo; ele só se
  sustenta quando encostado nos 66 verbetes reais do app e nas metas que o produto atende de fato.
- **Correção da mesma sessão (ao escrever o primeiro roteiro):** o ritual declarava total
  **5:05 / 2:00**, mas a soma dos tempos por bloco é **5:00 / 1:55**. O total em
  `SERIE_INDICADORES.md` §6 passou a ser a soma, e a tolerância de publicação (4:50–5:10 /
  1:50–2:05) ficou registrada como tolerância de edição. Prática em `docs/PRATICAS.md`.

---

## 2026-12-10 - sessão 2: primeiro roteiro da série — `IND-F3-01-ROE`

- **Entregue (primeiro roteiro de indicador, formato completo):**
  - `marketing/VIDEOS/IND-F3-01-ROE/ROTEIRO.md` — ritual de 9 blocos no formato técnico de
    2 colunas (skill `roteiro-video`): gancho, onde o indicador entra, ficha, o que responde,
    exemplo, como ler, quando engana, aviso, fechamento com **irmãos** (ROIC · Dívida sobre
    Patrimônio · Margem Líquida). Inclui os dois timing (5:00 e o corte de 1:55 do mesmo take),
    **texto corrido para decorar** e os metadados de YouTube (título de 52 caracteres com a
    palavra-chave no início, thumbnail `ALAVANCADA?` de 11, descrição com timestamps e
    disclaimer, tags, legenda).
  - `marketing/VIDEOS/IND-F3-01-ROE/CHECKLIST.md` — antes/depois de gravar, tabela dos 9 blocos
    com takes, atenção nos blocos difíceis, pré-publicação e as 3 perguntas de autoavaliação para
    o comentário fixado.
  - `marketing/VIDEOS/IND-F3-01-ROE/NOTAS_EDICAO.md` — montagem bloco a bloco, os **três
    infográficos padronizados** que viram molde dos outros 65 (a ficha do B3, a régua
    P10/mediana/P90 do B6, as "duas fontes de dinheiro" do B4 reaproveitada quebrada no B7),
    tabela de lettering, tratamento do b-roll e a marcação do corte de 1:55.
- **Exemplo escolhido e reservado:** **impressora 3D sob encomenda** (tipo C), com a situação do
  ROE definida no roteiro — capital dos donos R$ 4.000 · lucro do ano R$ 1.400 → **35%**; caso
  ruim R$ 200 → **5%**; armadilha R$ 1.000 → **140%** (valor corrigido na sessão de 11/12: a conta
  honesta desconta o juro e dá **100%**). Criado o **registro de exemplos
  consumidos** (§4) em `BANCO_EXEMPLOS_MICRONEGOCIOS.md` para os 65 roteiros seguintes não
  repetirem a mesma situação com os mesmos números.
- **Correções e achados desta parte da sessão:**
  - `SERIE_INDICADORES.md` §6 — total corrigido para a **soma dos blocos** (5:00 / 1:55) com nota
    explicando que 5:05/2:00 é o que sai na publicação, não tempo de bloco.
  - O exemplo da impressora já era usado em `docs/temp/02-roi-roic.md` com **outros números**
    ("ROI 20% ao mês", "a impressora se paga em 5 meses"). Registrado no banco: ao converter o
    draft no vídeo do **ROIC** (`IND-F3-16`), manter a máquina como personagem, **trocar os
    números** e não usar payback em meses (leitura de promessa). A alternativa prevista no banco é
    o `food truck metade financiado`.
  - O roteiro nomeia o ROIC como irmão, mas ele está na **onda 2** (Profissional): registrado no
    B9 que, se ainda não estiver publicado, a frase vira "terá vídeo próprio" — não prometer o
    que ainda não existe.
- `marketing/VIDEOS/BACKLOG_INDICADORES.md` — linha 1 do ROE: roteiro ✅, status *roteiro pronto,
  a gravar*.
- `docs/PRATICAS.md` — duas práticas novas: **alvo é a soma dos blocos, não o número redondo**;
  **exemplo do bloco 5 se reserva por indicador e se registra ao usar**. E os tempos da prática de
  formato fixo passaram a 5:00 / 1:55.
- **Não verificado:** nada gravado, nada publicado; a régua "pares → setor → bolsa", a convicção e
  a abstenção do ROE não foram conferidas na tela do app (só no guia D27); o campo "Plano: Básico"
  da ficha depende de P24 (nome dos planos na tela) continuar confirmado; thumbnail real ainda não
  produzida.

---

## 2026-12-10 - sessão 3: segundo roteiro — `IND-F3-02-MARGEM-OPERACIONAL` (e a série volta a um por vez)

- **Entregue:** `marketing/VIDEOS/IND-F3-02-MARGEM-OPERACIONAL/` completo (ROTEIRO + CHECKLIST +
  NOTAS_EDICAO), no mesmo molde do ROE: 9 blocos somando **5:00**, mapa do corte de **1:55**, texto
  corrido (**789 palavras** ≈ 5:16 a 150 palavras/min, dentro da calibração), título de 57 caracteres
  (`Margem Operacional: o que sobra antes de juros e impostos`), thumbnail `O QUE SOBRA`.
- **Decisão de exemplo (troca ainda na escrita):** o roteiro começou com **marmitaria**, e o banco de
  exemplos já reserva **marmita fitness** para a **Liquidez Corrente** — também onda 1. Substituído por
  **bolo de pote na porta da faculdade** (tipo B): venda R$ 12.000 (800 × R$ 15) · produto R$ 4.800 ·
  operar R$ 3.600 → **30%** · cacau barato → **40%** · concorrente no portão + fornecedor repassando
  aumento → **10%**. Registrado no §4 do banco e na linha da §3 (Margem Operacional = bolo de pote,
  **reservado**).
- **Molde novo da família (artefato de produção):** a **escada das margens** — uma barra de R$ 100 em
  quatro estados (vendida → bruta → operacional → líquida), com proporção real dos pedaços do exemplo
  (produto 40 · operar 30 · sobra 30). Criada no NOTAS_EDICAO deste vídeo; `IND-F3-03-MARGEM-BRUTA`
  usa os estados 1→2 e `IND-F3-04-MARGEM-LIQUIDA` usa os quatro. Preparar a arte **em camadas**,
  exportando os três recortes do mesmo projeto.
- **Decisão de ritmo da produção (Ivan):** a escrita **volta a um vídeo por vez, sob pedido**. Um
  rascunho de `IND-F3-03-MARGEM-BRUTA/ROTEIRO.md` chegou a ser aberto durante a sessão e foi
  **removido** por estar incompleto (sem CHECKLIST e NOTAS_EDICAO); a linha 3 do backlog continua
  ⚪. Nada do que existia fora do pedido foi mantido.
- `marketing/VIDEOS/BACKLOG_INDICADORES.md` — linha 2 (Margem Operacional) ✅ / 🟡, exemplo marcado
  como reservado; contagem da onda 1: **2 roteiros prontos** (2 de 17).
- **Não verificado:** nada gravado; os três números do exemplo são inventados e não foram conferidos
  contra dado de empresa; a arte da escada ainda não existe; as pendências de P23/P24, preço do
  checkout e thumbnail por família seguem as mesmas da sessão 2.

---

## 2026-12-08 - sessão: guia "Rituais" + espelho dos planos do código

- **Entregue:** guia `marketing/producao/recursos/RITUAIS_INDICADORES_FUNDAMENTALISTAS.md`
  (criado 07/12) — 66 verbetes fundamentalistas "sem economês"; blocos "solvência/
  insolvência", "Três palavras de balanço" (EBITDA/PL/Caixa) e a subseção "A régua
  setorial" (cascata indústria→setor→tipo).
- **Decisões registradas:** `docs/DECISOES.md` D27 (estrutura do guia) e D28
  (P23 + P24), fechadas 08/12: **P23 (CAGR de 3 anos) segue em aberto** — o verbete
  fica Profissional; **P24 (apelidos de liquidez) = a documentação reflete o código,
  os projetos front/back são a fonte da verdade** — apelides ficam só como proposta.
- **Alinhamento docs↔código:** `veredito-api/docs` (planos, PRD,
  DESIGN_CALIBRAGEM_INDICADORES, ESPECIFICACAO_TECNICA, indicadores-tecnicos) atualizado
  para espelhar `plano.py` — rebalance 17/28/21, família Valuation de volta ao
  PROFISSIONAL, `mfi`/`rsi_classico` e `renko_rapido` corrigidos.
- **Pendência de código (não de docs):** o espelho do front `indicadoresPorPlano.ts`
  ainda diverge de `plano.py` em 11 fundamentalistas + `mfi` (técnico). Sincronizar
  com o back.
- Motivo: o guia espelha os planos e a régua setorial; os docs tinham que acompanhar
  o `plano.py` para não contradizer o que o app entrega de verdade.
- **Decisão registrada (D29):** **não haverá analista CNPI.** A recomendação passa a vir
  dos critérios e metas definidos pelo próprio usuário, aplicados por processos
  determinísticos. Derruba D22/D24/D26 e o backlog de credenciamento; encerra P16–P19 como
  sem efeito. **D23 (o vídeo nunca recomenda) permanece.** Consequência imediata: o
  bloqueio regulatório que travava este repositório some, e o gate comercial passa a ser só
  validação de cobrança.
- **Decisão registrada (D31):** removida a coluna **B.A.S.E.** do `/screener`, o rótulo
  "Menor risco" e o filtro `somente_base` do contrato, nos três repositórios. A
  classificação era casamento de texto de setor/indústria — não media o ativo, carregava
  a nomenclatura de um método de terceiros e era a afirmação de risco mais direta que o app
  exibia. Estabilidade passa a ser lida por `amplitude_anual` e `beta`. Consequência para cá:
  `marketing/producao/recursos/RITUAIS_INDICADORES_FUNDAMENTALISTAS.md` corrigido (a lista de
  colunas clicáveis citava B.A.S.E.); **qualquer material gravado antes de 08/12 que mostre a
  coluna ou diga "menor risco" precisa de regravação ou aviso na descrição**.
- Referências: `meetings/2026-12-08_session.md` (a registrar no fechamento do dia).

---

## 2026-12-05 - Ivan

- Entregue: primeiro `end-day-closure` executado — estrutura documental validada
  (`meetings/2026-12-05_session.md`, `docs/PRD.md` status atualizado,
  `stakeholders.md` alinhamento registrado, `docs/HISTORICO.md` esta entrada).
- Mudanças de documentação preparadas para commit: `CLAUDE.md` (seção Referência
  Global com lições 2026-11-04) e `docs/PRD.md` (seção Próximos Passos preenchida).
- Próximo marco definido: validação de cobrança (Opção 2 Business Case — 5
  pagantes desconhecidos em 90 dias).
- Referência: `meetings/2026-12-05_session.md`

---

## 2026-09-16 — Ivan

- Entregue: estrutura de memória documental criada neste projeto
  (`docs/HISTORICO.md`, `meetings/`, `stakeholders.md`) e secao de status
  adicionada ao `docs/PRD.md`.
- Motivo: nenhum dos 4 sub-projetos tinha a estrutura que as skills
  `start-day-briefing` e `end-day-closure` esperam, entao o histórico de
  atualizações não vinha sendo registrado.
- Referência: `meetings/2026-09-16_session.md`

---

## Histórico anterior a 2026-09-16

> **Pendente de validação.** Este projeto **não é um repositório git** — não ha
> `git log` de onde reconstruir a linha do tempo. O histórico anterior a
> 2026-09-16 existe apenas nos documentos de `docs/` e não pode ser datado
> com confianca. Ver `docs/DECISOES.md` para as decisões registradas.

**Ação recomendada:** versionar este projeto em git para que passe a haver
histórico rastreavel. ✅ **Concluído** — projeto versionado, commit inicial 57ffe67.

