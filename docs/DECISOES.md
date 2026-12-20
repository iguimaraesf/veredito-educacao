# Decisões e Contradições Resolvidas

Registro das contradições encontradas na reorganização de 27/08/2026, com prós e
contras avaliados. Decisões marcadas **[A CONFIRMAR]** foram tomadas para destravar o
trabalho e precisam do aval do Ivan.

---

## D1 — Duas trilhas de conteúdo coexistiam sem se reconhecerem

**Contradição.** `ESTRATEGIA_100_VIDEOS.md` descreve um canal aberto de 100 vídeos
sobre investir em geral. `plano-de-aulas/` descreve um curso de 15 módulos sobre usar
o aplicativo. Os dois se chamavam de "o projeto", com públicos e objetivos diferentes.

**Contra fundir** — são funis distintos: o canal capta quem nunca ouviu falar do
Veredito; o curso ativa quem já assinou. Fundir produziria vídeo que não capta nem ensina.
**Contra separar em dois repositórios** — compartilham tom, personas, linguagem oficial
e o mesmo criador. Separar duplicaria tudo isso.

**Decisão:** manter no mesmo repositório, **declaradas como duas trilhas**
(A: canal aberto · B: curso do app), com pastas distintas e a distinção escrita em
`../marketing/estrategia/README.md`. O vídeo 01 pertence às duas: abre o canal e é a aula 0 do curso.

---

## D2 — Público-alvo com três faixas de renda incompatíveis

**Contradição.**

| Fonte | Faixa |
|---|---|
| `CLAUDE.md` (antigo) | R$ 1.000 – 5.000/mês |
| `BRIEFING_ESTRATEGICO.md` | R$ 2.000 – 6.000/mês |
| `../marketing/plano-de-aulas/05-veredito_consolidado.md` | R$ 5.000 – 10.000/mês |

Nenhuma das três batia com a única fonte com evidência: a análise comportamental
(n=17) observa **R$ 2.824 – R$ 14.120**, com corte relevante em **R$ 7.060**.

**Prós de manter a faixa baixa (1k–5k)** — público maior, discurso mais inclusivo.
**Contras** — renda baixa é justamente a barreira que a própria pesquisa aponta
("sobra de R$ 100 não é suficiente"); e o próprio roteiro do vídeo 01 já diz que
"renda variável é pra quem já tem renda". A faixa baixa contradiz o produto.

**Decisão:** adotar a faixa observada (**R$ 2.800 – 14.000**, corte em R$ 7.060) como
única referência, e segmentar por **persona**, não por renda isolada. As outras faixas
foram removidas dos documentos ativos.

---

## D3 — Duas versões divergentes de cada documento de marketing

**Contradição.** Sete documentos existiam em duas versões (raiz e
`MARKETING_E_SKILLS/marketing/`), com números diferentes — por exemplo a meta de
receita aparecia só na versão curta.

**Decisão:** manter as versões da raiz (mais completas), mover as curtas para
`_arquivo/marketing-condensado/`. Duas versões divergentes do mesmo documento era a
maior fonte de confusão do repositório.

---

## D4 — Skills de código dentro do repositório de educação

`MARKETING_E_SKILLS/skills/` continha skills de Alembic, Next.js, React, Jest, Pytest
e cache Postgres — do código do Veredito, não de educação.

**Decisão:** movidas para `_arquivo/skills-tecnicas-do-app/`. **Ação sugerida ao Ivan:**
levar para `veredito-api` / `veredito-front` antes de apagar.

---

## D5 — Pasta de referência contaminada com saída do projeto

`marketing/tecnicas-cursos/multiplicadores/01-necessidades_publico_alvo.md` *(movido para `_arquivo/duplicatas/`)* não era a transcrição
da aula 01: era um documento já aplicado ao Veredito, sobrescrevendo a fonte.

**Decisão:** movido para `_arquivo/duplicatas/`. A versão aplicada e mais completa
está em `../marketing/plano-de-aulas/01-veredito_publico_alvo.md`. **Perda registrada:** a
transcrição genérica da aula 01 não existe mais. `tecnicas-cursos/` passa a ser
somente leitura.

---

## D6 — Qual é o vídeo 02

**Contradição.** `CLAUDE.md` dizia "Abrir corretora em 5 min"; o cheat-sheet do
`CHECKLIST.md` do vídeo 01 dizia "Próximo: corretora 5 min"; mas o roteiro do vídeo 01
promete "vou mostrar a tela do Veredito" e existe `VIDEOS/02-COMO_FUNCIONA_VEREDITO/`.

**Prós de "abrir corretora"** — utilidade imediata, boa busca orgânica.
**Contras** — não é sobre o produto, adia a demonstração já prometida no vídeo 01, e
quebra o gancho. Um gancho não cumprido custa retenção no exato ponto em que ela é
mais frágil (vídeo 2 de um canal novo).

**Decisão:** vídeo 02 = **"Como Funciona o Veredito"**. "Abrir corretora" vira vídeo
posterior. `CLAUDE.md` e o checklist foram corrigidos.

---

## D7 — Duração e formato do vídeo 01

**Contradição.** `ESTRATEGIA_SERIE`/`plano-de-aulas` falam em vídeos de ~5 min;
o roteiro do 01 mirava 4:30–5:30; a seção 3 sozinha tinha 120 s com sete mensagens
distintas — a aula 06 dos multiplicadores é explícita: estimar CH **por atividade**,
porque no todo sempre se subestima.

**Decisão:** manter 5 min como alvo, mas **quebrar a seção 3** em blocos com função
única cada. Ver `../marketing/VIDEOS/01-SOU_OU_NAO_SOU/ROTEIRO.md`.

---

## D8 — Formato do roteiro

O roteiro do 01 estava em texto direto. A aula 08 de criação-de-conteúdo apresenta
duas opções, e recomenda o **roteiro técnico de 2 colunas** (áudio/vídeo + tempo de
cena + descrição) por ser mais adaptável e por instruir a edição.

**Contra o texto direto** — bom para narração simples, mas não diz nada ao editor, e
o vídeo 01 tem lettering, cortes e b-roll previstos em `NOTAS_EDICAO.md` que ficavam
órfãos do roteiro.

**Decisão:** roteiro técnico de 2 colunas como padrão do projeto, com o texto corrido
preservado logo abaixo para memorização e teleprompter. Virou a skill `roteiro-video`.

---

## D9 — Escopo do vídeo 02

**Problema.** O roteiro original do vídeo 02 fazia um tour completo do app — carteira,
detalhe de ativo, histórico, adicionar ativo — em cinco minutos. São quatro módulos
diferentes (1, 5, 6 e 7) espremidos num só, e nenhum caberia direito.

Pior: continha **duas violações diretas** da linha editorial. A fala *"os indicadores
mostram que é bom momento pra comprar"* é recomendação explícita, e PETR4 aparecia
como exemplo de sinal favorável sem qualquer ressalva — ou seja, ativo específico
apontado como oportunidade.

**Decisão:** vídeo 02 reduzido ao aula 1 (o que o app faz e o que não faz), com
**uma** análise inteira na tela para cumprir o gancho do vídeo 01. O tour fica para os
módulos 5 a 7. O ativo da demonstração passa a vir com aviso falado e com rodapé fixo
`EXEMPLO — NÃO É SUGESTÃO` durante todo o bloco.

**Regra derivada:** em qualquer vídeo de demonstração, o ativo usado precisa de aviso
falado **e** de rodapé visual. Um só não basta: quem assiste sem som vê o ativo sem a
ressalva.

---

## D10 — Notas de edição duplicadas em cada vídeo

O `NOTAS_EDICAO.md` do vídeo 01 tinha ~9 KB, dos quais a maior parte era workflow
genérico de OBS, Audacity e CapCut — que se repetiria idêntico em 16 vídeos.

**Decisão:** o genérico foi para `../marketing/producao/GUIA_EDICAO.md` (um só, com o padrão de
lettering e cores do canal). Cada `NOTAS_EDICAO.md` ficou com o que é específico do
vídeo: montagem, mapa de lettering, decisões de edição e verificação própria.

---

## D11 — P1 já estava respondida no PRD do app

**Correção de diagnóstico.** A pendência P1 (planos e preços) foi registrada como
aberta na primeira passagem. Estava errada: `../produto/PRD.md` § 4.6 já traz a tabela
completa — Grátis (R$ 0), Básico (R$ 19,90 / R$ 199), Profissional (R$ 97 / R$ 970) e
IA (R$ 197 / R$ 1.970), com a matriz de recursos por plano.

**P1 encerrada.** Duas ressalvas para quem for roteirizar:

1. O preço real vem do banco em tempo real, conforme nota no próprio PRD. **Nenhum
   vídeo deve dizer um preço em voz alta** — o vídeo dura anos, o preço não.
2. O plano gratuito cobre apenas **6 ativos** da B3. A fala "veja com as ações que você
   acompanha" (vídeo 02, B5) só é verdadeira a partir do Básico. Manter a recomendação
   de começar pelo grátis, mas sem prometer cobertura que ele não tem.

---

## D12 — "Termômetro de compra/venda" no PRD do app

**Contradição encontrada.** `../produto/PRD.md` § 4.6 descreve o plano gratuito como
*"Termômetro de **compra/venda**"*, enquanto a tabela de recursos logo abaixo, no mesmo
documento, usa *"Termômetro de **oportunidade**"*.

A segunda é a correta pela linguagem oficial (`../produto/visao.md`), que lista
"Compra" e "Venda" entre os termos a **remover**.

**Decisão:** "termômetro de oportunidade" é o termo válido em todo material de
educação. Nenhum vídeo, descrição ou recurso pode usar a outra forma.

**Ação para o Ivan:** corrigir a linha no PRD do aplicativo. Não editei `produto/`
porque é referência do repositório de código — a correção pertence lá. Enquanto não
for corrigida, é a única frase do PRD que contradiz a regra número 1 do produto.

---

## D13 — O curso pressupunha uma personalização que o app não tem ⚠️

**Achado.** Uma auditoria independente dos quatro roteiros encontrou isto: o bloco B5
do vídeo 04 mostrava a folha de perfil virando **configuração no app** — objetivo,
prazo e tolerância a risco — e afirmava que *"é isso que faz o app te mostrar coisas
diferentes das que ele mostra pra mim"*.

Essa funcionalidade **não existe**. `../produto/PRD.md` define perfil como *"usuário
edita nome completo; e-mail é somente leitura"*, e a palavra "tolerância" não aparece
no PRD. Gravar o bloco exigiria encenar uma tela inexistente e afirmar, em vídeo
permanente, algo falso sobre o produto.

**O problema é maior que um bloco.** A suposição está espalhada:

| Onde | O que afirmava |
|---|---|
| `../VIDEOS/04-.../ROTEIRO.md` B5 | a folha vira configuração no app |
| `../marketing/producao/recursos/WORKSHEET_PERFIL.md` | "leve para a configuração do app" |
| `../marketing/producao/recursos/INFOGRAFICO_FAZ_NAO_FAZ.md` | "**Adapta** a leitura ao seu objetivo, prazo e tolerância" |
| `../plano-de-aulas/00-...md` mód. 3 e 4 | "configurar objetivos e preferências" |
| `../marketing/plano-de-aulas/01-veredito_publico_alvo.md` | "preencher corretamente seu perfil e seus objetivos" |
| `../docs/PRD.md` objetivo geral 2 | "configurar perfil, objetivos e preferências" |

Ou seja: o desenho do curso foi feito a partir da **visão** do produto, não do produto
que existe hoje.

**Opções avaliadas.**

*Construir a personalização antes de gravar* — resolveria tudo e é coerente com o
modelo conceitual de `../produto/visao.md`, mas trava a produção de conteúdo por tempo
indeterminado e inverte a prioridade declarada no MVP (primeiros assinantes pagantes).

*Gravar assim mesmo, "vai existir logo"* — inaceitável. Vídeo dura anos e a afirmação
é verificável por qualquer pessoa que abra o app.

*Reescrever o conteúdo para o produto atual* — escolhida.

**Decisão:** o material passa a descrever o app como ele é hoje. O B5 do vídeo 04 foi
reescrito para dizer o contrário do que dizia — que o app **não** sabe o seu prazo, o
seu bolso nem o seu estômago, e que por isso a folha fica com você, do lado de fora.

**O resultado ficou melhor que o original.** A versão nova reforça a tese central do
canal — a ferramenta não decide por você — em vez de prometer personalização. A folha
não perdeu função: ela deixou de ser formulário de cadastro e virou o filtro pessoal
que a pessoa aplica ao ler a tela.

**Pendente:** os módulos 3 e 4 do plano de aula e o objetivo geral 2 do PRD ainda
falam em "configurar objetivos e preferências". Precisam ser revistos quando os
roteiros desses módulos forem escritos — ver P8.

---

## D14 — Auditoria de conformidade como etapa fixa

Os quatro roteiros passaram por uma auditoria independente, feita por um agente que
não os escreveu, contra `../marketing/estrategia/LINHA_EDITORIAL.md`, as regras de negócio do
`PRD.md` e a linguagem oficial de `../produto/visao.md`.

Achados corrigidos: funcionalidade inexistente (D13), promessa de cobertura do plano
gratuito que a própria D11 mandara corrigir e que passara batido, preço de terceiro
dito em voz alta ("curso de dois, três mil reais" — RN8 vale para preço de qualquer
um), "compra ou vende" usado afirmativamente no CTA do vídeo que estabelece a regra,
"confiança" reintroduzida como glosa de "convicção", ausência de disclaimer falado
nos vídeos 03 e 04, uma frase que fechava a decisão pelo espectador, e uma comparação
de aportes que soava como projeção de retorno.

**Decisão:** auditoria independente vira etapa obrigatória antes de qualquer gravação.
O autor do roteiro não audita o próprio roteiro — sete dos nove achados estavam em
trechos que o próprio arquivo declarava conformes.

**Segunda rodada.** As correções foram reauditadas por um terceiro agente, e a
reauditoria encontrou **defeitos introduzidos pela própria correção**: o disclaimer
falado foi colado duas vezes em linhas de tabela quebradas nos vídeos 03 e 04, e não
chegou ao "texto corrido" — que é justamente o que se decora para gravar. A
funcionalidade inexistente da D13 também sobrevivera na descrição do YouTube, num
capítulo e num item de checklist do vídeo 04.

Lição registrada: **corrigir é tão arriscado quanto escrever.** Toda rodada de
correção precisa de reauditoria, e a verificação tem de cobrir o texto corrido e os
metadados, não só as tabelas de bloco. Hoje existe uma checagem programática
(tabelas fechadas, disclaimer presente no texto corrido, soma dos tempos igual à
duração declarada) que roda antes de considerar um roteiro pronto.

**Achado que não foi corrigido, por discordância:** a auditoria apontou *"nunca invista
em renda variável dinheiro que você vai precisar"* (vídeo 03) como recomendação. É
orientação prudencial de proteção ao consumidor, não indicação de ativo, prazo ou
alocação — e retirá-la deixaria o vídeo pior e o espectador menos protegido. Mantida.

---

## D15 — Duração das aulas passa a ser faixa de 5 a 10 minutos

**Decisão do Ivan.** O curso era de aulas de ~5 min fixos.

**O que a mudança exigiu.** "Entre 5 e 10" não é um número — é uma faixa, e faixa sem
critério vira escolha arbitrária. Três definições novas:

1. **Regra de escolha** (plano de aula §4): começa em 5 e soma por conceito novo,
   demonstração longa, produção de artefato, limite a explicar e consolidação. Passou
   de 10, são duas aulas.
2. **Duração alocada aula a aula**, de 6 a 9 min. Uniformizar seria repetir o erro que
   a aula 06 dos multiplicadores adverte — estimar o todo em vez da atividade.
3. **Estrutura padrão vira proporção**, não segundos fixos, para servir a qualquer
   ponto da faixa. E **recapitulação de 20–30 s passa a ser obrigatória acima de 7 min**,
   porque em vídeo longo o começo se perde.

**Carga horária: 80 → 116 minutos.**

**Regra de qualidade registrada:** duração é consequência do conteúdo, nunca meta.
Vídeo esticado para bater minutagem perde retenção — que é o KPI que sustenta o canal.
Nenhum dos quatro roteiros foi preenchido para chegar ao alvo; todos ganharam conteúdo
que faltava:

| Vídeo | De | Para | O que entrou |
|---|--:|--:|---|
| 01 | 4:58 | 6:00 | Tradução de um termo técnico na prática; a ressalva "ensinar ≠ prometer", que resolvia a contradição de elogiar um curso pago e criticar vendedores de curso |
| 02 | 5:10 | 7:00 | **Uma segunda análise, com resultado oposto** |
| 03 | 5:23 | 8:00 | **Concentração de carteira** — o único risco controlável que o curso não mencionava antes da aula 9 — e a recapitulação |
| 04 | 5:15 | 9:00 | **Ivan preenche a própria folha antes de pedir**; bloco de revisão periódica; a pausa real para o aluno escrever |

O bloco novo do vídeo 02 também **resolve um risco residual** apontado na auditoria
anterior: um único ativo aparecia associado a um único veredito num vídeo que dura
anos. Com duas análises opostas, a leitura de "o app aprova" deixa de existir.

---

## D16 — Terminologia: aula, vídeo, trilha

**Problema.** "Aula", "módulo" e "vídeo" vinham sendo usados como sinônimos, e a
numeração já tinha divergido: o vídeo 01 é a aula 0, porque a abertura do canal existia
antes de o curso ser desenhado.

**Decisão:** **aula** é a unidade didática (0 a 15); **vídeo** é o arquivo publicado
(01 a 16); **trilha** é o conjunto. "Módulo" foi abandonado. Sempre dizer qual das duas
numerações se está usando.

---

## D17 — Definições de operação que faltavam

A mudança de duração expôs quatro decisões que estavam implícitas ou espalhadas.
Registradas no plano de aula §9:

| Definição | Escolha | Por quê |
|---|---|---|
| **Onde ficam as autoavaliações** | Comentário fixado do vídeo | Formulário exige ferramenta, coleta dado pessoal e ninguém preenche sem incentivo. Comentário é gratuito e ainda gera engajamento, que é KPI |
| **Definição de pronto** | 10 itens, incluindo soma dos blocos = duração da aula e auditoria independente aprovada | Estava espalhada em três checklists diferentes |
| **Quando o app muda** | Tabela de 5 níveis, de "não regravar" a "despublicar". Revisão a cada 6 meses ou a cada release que mexa em tela | As aulas 4 a 14 envelhecem juntas e não havia regra |
| **Ordem de gravação** | Na ordem das aulas, porque a cadeia de ganchos torna a ordem obrigatória. Exceção: as aulas sem demonstração (0, 2, 3, 10) podem ir em bloco | Não estava dito em lugar nenhum |

---

## D18 — YouTube-first: sem PDF, sem site, sem link

**Decisão do Ivan.** *"Não tem PDF nenhum. Todo o texto está sendo gerado agora. Tudo é
pensado inicialmente para YouTube. Depois penso em outras plataformas."*

Isso **fecha a P12** e corrige uma suposição minha: eu vinha tratando os cinco recursos
de apoio como PDFs hospedados numa URL, e tinha marcado os vídeos 03 e 04 como
bloqueados por causa disso. Não estavam — o bloqueio era invenção minha.

**Como os recursos passam a ser entregues:**

| Recurso | Onde |
|---|---|
| Folha de perfil (aula 3) | Comentário fixado dos vídeos 03 e 04, em texto |
| Checklist da rotina (aula 13) | Comentário fixado do vídeo 14 |
| Plano de uma página (aula 15) | Comentário fixado do vídeo 16 |
| Glossário (aula 7) | Verbetes do Veredito no vídeo 08; os demais distribuídos |
| Infográfico faz/não faz | Imagem no próprio vídeo 02 |

**Por que comentário fixado, e não descrição com link:** link na descrição derruba
retenção — a pessoa clica antes de assistir — e é justamente o que
`../marketing/estrategia/SEO_E_METADADOS.md` já proíbe nas três primeiras linhas. Comentário fixado
é gratuito, copiável, aparece para todos e não tira ninguém do vídeo.

**Consequência de projeto:** todo recurso precisa funcionar como **texto puro** — linhas
curtas, sem tabela complexa, sem depender de negrito. Os arquivos em
`producao/recursos/` são a fonte; a versão colada é uma simplificação deles. Registrado
como **RNF5** no PRD.

Quando houver outra plataforma, aí sim vale gerar PDF. Não antes.

---

## D19 — Segunda auditoria dos roteiros expandidos

A expansão para 5–10 min passou por auditoria independente. Achados corrigidos:

| Gravidade | Achado | Correção |
|---|---|---|
| **ALTA** | O segundo ativo do vídeo 02 entrava sem aviso falado — e é justamente o que sai com resultado **negativo**, colado a uma empresa real num vídeo que dura anos | Ressalva falada acrescentada ao B3, dizendo "não é boa **ou ruim**" e "nem a favor nem contra" |
| **ALTA** | A inserção de blocos novos deslocou a numeração, e os controles de RN3, RN11 e da folha nos checklists passaram a apontar para os blocos errados | 20 referências corrigidas nos seis arquivos de checklist e notas |
| MÉDIA | O bloco de concentração dizia "dividiu em **dez**" — número vira alvo de alocação, contra a regra do próprio bloco | "entre várias", na fala, no infográfico e na autoavaliação |
| MÉDIA | "confiante" reintroduzido ao lado de "convicto" no bloco novo | Trocado por "convicto". Item de verificação acrescentado ao vídeo 03, que não tinha |
| MÉDIA | "trinta mil" dito uma segunda vez, contra a norma de dizer o número uma só vez | Vídeo 04 passa a referenciar sem repetir o número |
| MÉDIA/BAIXA | Contagem de blocos nos títulos dos checklists; consolidado prometendo duas coisas ao vídeo 05; plano ainda prometendo a personalização negada pela D13; "módulo" ainda em uso | Corrigidos |

**Padrão que se repete, agora pela terceira vez:** o erro não está no que se escreve do
zero — está no que a edição **desloca** e ninguém revisa. Primeiro foram as tabelas
quebradas pela correção; agora foi a numeração deslocada pela expansão. Nos dois casos,
arquivos que se declaravam conformes apontavam para o lugar errado.

**Regra derivada:** ao inserir ou remover um bloco de um roteiro, **reindexar
obrigatoriamente** o `CHECKLIST.md` e o `NOTAS_EDICAO.md` da mesma pasta antes de
considerar a alteração terminada. Incluído na definição de pronto (plano de aula §9.2).

---

## D20 — Business Case criado; Model Plan rebaixado a documento de posicionamento

**Pedido do Ivan:** *"Foi criado `BUSINESS_MODEL_PLAN.md` e ficou muito bom. Mas o que
eu queria ter falado era pra criar um Business Case."*

São documentos diferentes: o Model Plan descreve **como o negócio funciona**; o Business
Case avalia **se vale a pena investir nele**, comparado com não fazer nada. O segundo é
documento de decisão, com opções, custos, critérios de parada e riscos.

**Decisão:** `BUSINESS_CASE.md` passa a ser a referência para qualquer decisão que
envolva dinheiro ou prazo. O `BUSINESS_MODEL_PLAN.md` permanece válido para
posicionamento, personas e pilares de conteúdo, com aviso no topo.

**Oito divergências financeiras** foram encontradas no Model Plan e estão listadas no
Business Case §10. A mais séria: *"LTV:CAC = ∞ (sem CAC; 100% orgânico)"* — o CAC é o
tempo do Ivan, ~90 horas para a trilha B, ou 2,1 h por assinante no cenário base. Tratar
como zero apaga do documento o único recurso realmente escasso do projeto.

**Recomendação central do Business Case:** validar cobrança **antes** de produzir as 16
aulas. A incerteza crítica não é audiência, é se alguém paga — e isso custa 20 horas
para descobrir, contra 90 do curso completo. Gate de 90 dias com critério escrito.

**Descoberta de produto que saiu da análise (R1):** o plano gratuito cobre 6 ativos
fixos, e a carteira do entrevistado tem ETFs, BDRs e FIIs fora dessa lista. A pessoa que
descreveu o produto espontaneamente **talvez não consiga testá-lo** — e ela disse
explicitamente que testa antes de assinar. É problema de desenho de funil, barato de
corrigir, e é a recomendação de produto mais importante do documento.

**Achado de custo:** R$ 180/mês de contabilidade para uma empresa parada, sem emitir
nota, é 22% do custo mensal. Somado a uma revisão do plano de IA, o break-even cairia de
42 para 25 assinantes — sem depender de nenhum usuário. **Confirmar com a contadora
antes de agir**: pode ser exigência para manter o CNPJ.

---

## D21 — Entrevista com Keller entra na base: amostra vai de 17 para 19

A entrevista conduzida pelo Ivan com Keller e um segundo participante foi analisada e
indexada em `../pesquisa/publico/analise-entrevista-keller.md`.

**Vale mais que o questionário** para decisão de produto, porque capta comportamento
relatado — o que a pessoa fez, pagou e abandonou — e não opinião declarada.

Quatro achados que mudam a base:

1. **A tese do produto já é praticada à mão.** Keller compara recomendações de várias
   fontes "pra ver o que casava" — consenso manual. O produto não precisa ser explicado,
   precisa ser reconhecido.
2. **Disposição a pagar é fato, não hipótese.** Ele assinou a Suno e cancelou — por
   **formato** (relatório longo demais), não por preço. É a evidência mais favorável do
   dossiê: o concorrente falhou exatamente onde o Veredito aposta.
3. **A condição de compra é prova.** *"Primeiro eu vou fazer um teste."* Histórico
   verificável vira pré-requisito de conversão, não recurso desejável.
4. **O concorrente real é gratuito** (Status Invest), e a âncora de preço é R$ 0.

**Risco novo mapeado (R2):** ele nunca vendeu nenhum papel, nem com 99% de prejuízo. Um
sinal "desfavorável" bate numa parede comportamental. A régua de sucesso do produto não
pode ser "o usuário seguiu o sinal".

---

## Pendências que dependem do Ivan

| # | Pergunta | Bloqueia | Estado |
|---|---|---|---|
| ~~P1~~ | ~~Preço e benefício dos 3 planos~~ | — | ✅ **Fechada** — ver D11 |
| P2 | Frequência real de publicação que consegue sustentar | Cronograma, CTA dos vídeos | 🔴 Aberta |
| P3 | Instagram entra agora ou depois do canal firmar? | `estrategia/` | 🔴 Aberta |
| P4 | Metas numéricas de 30/60/90 dias | `../marketing/estrategia/KPIS.md` | 🔴 Aberta |
| P5 | As 30–50 entrevistas de `../produto/visao.md` serão feitas? | Validação das personas | 🔴 Aberta |
| P6 | Qual ativo usar nas demonstrações? | Vídeos 02 e todos os de tela | 🟡 Sugestão abaixo |
| P7 | Corrigir "termômetro de compra/venda" no PRD do app | Consistência da linguagem | 🟡 Ver D12 |
| **P8** | **O app vai ganhar perfil com objetivo, prazo e tolerância a risco?** | Módulos 3 e 4, objetivo geral 2 do PRD | 🔴 **Aberta — ver D13** |
| P9 | As análises fundamentalistas (plano Profissional) saem antes do módulo 7? | Módulo 7 e o glossário | 🔴 Aberta |
| **P13** | **Quanto o público pagaria?** Ninguém foi perguntado — é o maior buraco da pesquisa | Preço, projeções, todo o Business Case | 🔴 **Aberta** |
| **P14** | **O plano gratuito permite o teste que o usuário exige antes de pagar?** (risco R1) | Conversão inteira | 🔴 **Aberta — produto** |
| **P15** | Dá para reduzir os R$ 180/mês de contabilidade da empresa parada? | Break-even cai de 42 para 25 | 🟡 Confirmar com a contadora |
| P10 | O plano gratuito cobre só 6 ativos e 2 indicadores. Isso basta para a tarefa da aula 1? | Tarefa do vídeo 02 | 🟡 Aberta |
| ~~P16~~ | ~~Percentual de participação do sócio CNPI~~ | — | ✅ **Sem efeito (08/12)** — não haverá sócio CNPI. Ver D29 |
| ~~P17~~ | ~~Os R$ 2.000/mês do credenciamento são custo total ou incremento sobre os R$ 832?~~ | — | ✅ **Sem efeito (08/12)** — ver D29 |
| ~~P18~~ | ~~Quem é o analista substituto exigido pelo art. 11?~~ | — | ✅ **Sem efeito (08/12)** — ver D29 |
| ~~P19~~ | ~~Segregação física de instalações (art. 16, IV) numa operação domiciliar~~ | — | ✅ **Sem efeito (08/12)** — ver D29 |
| P11 | Onde o curso vive? | Desenho da trilha B | 🟡 **YouTube** definido. Falta só decidir se a playlist é pública ou restrita |
| ~~P12~~ | ~~Onde os PDFs ficam hospedados?~~ | — | ✅ **Fechada** — não há PDF. Ver D18 |
| **P23** | **CAGR de 3 anos: o verbete do guia diz Profissional, mas as 4 fontes (código, espelho do front, ficha rápida, docs) dizem Completo.** Qual é o tier certo? | Guia `RITUAIS_…` verbete do CAGR 3a | 🟡 **Manter em aberto (08/12)** — verbete do guia fica Profissional; ver D28 |
| **P24** | **Apelidos de exibição dos dois indicadores de liquidez do Básico:** `liquidez` → "Liquidez Absoluta", `giro_negociacao` → "Liquidez Relativa". | Guia + `nomesIndicadores.ts` do front | 🟡 **Proposta não aplicada (08/12)** — docs refletem o código; ver D28 |

**Sobre P6:** sugestão de usar **sempre o mesmo ativo** em todas as demonstrações, e
que ele esteja entre os 6 do plano gratuito (PETR4, HGLG11, MXRF11, VALE3, MGLU3,
ITUB4) — assim quem assiste consegue reproduzir sem pagar. Usar o mesmo em todos os
vídeos deixa a pessoa comparar telas entre um módulo e outro. A escolha em si é sua.

**Sobre P11 — o que já está decidido e o que falta.** A plataforma é **YouTube**, e o
material todo é escrito para os recursos nativos dele (D18). Falta só um detalhe: a
playlist do curso é pública ou restrita?

Como o material foi escrito assumindo **pública** — as aulas 0 a 3 funcionam para quem
nunca ouviu falar do produto, e o comentário fixado é aberto a qualquer um —, seguir
assim não custa nada. Se você preferir restringir, é reversível, mas precisa ser dito
antes da aula 4: a partir dali o material assume que a pessoa tem conta, e num vídeo
público isso precisaria de mais contexto.

**Sobre P8:** é a decisão mais importante da lista. Se a personalização for
construída, os módulos 3, 4 e 8 mudam de forma e o vídeo 04 precisa ser regravado. Se
não for, o material atual já está correto e nada precisa mudar. Enquanto estiver em
aberto, **não escrever os roteiros dos módulos 4 e 8** — eles são os que mais dependem
da resposta.

**Sobre P9:** o `GLOSSARIO_INDICADORES.md` descreve seis análises fundamentalistas
(saúde financeira, endividamento, dividendos, valuation, crescimento, qualidade) que
`../produto/visao.md` marca como `EM BREVE`. O glossário já traz o aviso, mas o módulo
7 não pode ser gravado descrevendo-as como disponíveis.

**Sobre P4:** o vídeo 04 vai gerar a primeira medição real de perfil do público — a
pergunta dos 30% nos comentários. Vale esperar esse dado antes de fechar as metas.

---

## D22 — Credenciar uma PJ de análise, e falar COMPRA e VENDA

> **Superada em parte pela D24:** a PJ credenciada **não** será a Inavan Serviços, e sim
> uma empresa nova e dedicada. A Inavan continua como empresa de software e licencia o
> motor para ela. Ver também a **D25**, que corrige o custo.

**Decisão do Ivan, 06/09/2026.** O Veredito busca um sócio analista CNPI e credencia a
Inavan Serviços na APIMEC como analista pessoa jurídica. A partir da concessão, a
plataforma passa a dizer **COMPRA · NEUTRO · VENDA**, com semáforo verde/amarelo/vermelho.

**O que motivou.** A Res. CVM 20/2021 define relatório de análise como "quaisquer textos,
estudos ou análises sobre valores mobiliários específicos" (art. 1º, §1º), e estende isso a
vídeos (§2º). A única exclusão expressa é agência de rating. Ou seja: trocar "compra" por
"favorável" muda o vocabulário, não o fato gerador — a blindagem por vocabulário era mais
frágil do que parecia. Credenciar resolve de vez e ainda vira barreira de entrada, o que
responde o risco R3 (o concorrente real é gratuito).

**Contra credenciar** — custo fixo sobe de R$ 832 para ~R$ 2.832/mês, cria obrigação diária
de revisão e submete a operação a supervisão. **Contra não credenciar** — a zona cinzenta
continua, o produto permanece indistinguível de uma ferramenta gratuita, e o risco R6 fica
aberto indefinidamente. Decidiu-se credenciar.

**O que isso reverte, e quando.** A **D12** e a §2 da `../marketing/estrategia/LINHA_EDITORIAL.md`
proíbem COMPRA e VENDA. Elas continuam **válidas e obrigatórias** até o credenciamento ser
concedido. A troca é um *release gate* atrás de flag, não uma edição de texto — se o
credenciamento não sair, a linguagem antiga continua valendo. **Correção de 06/09/2026,
mesma sessão: o gate vale para o produto, não para os vídeos — ver D23.**

**Consequência de calendário.** O art. 11 exige diretor de compliance estatutário, em pessoa
distinta do diretor de análise. O Ivan seria esse diretor, sendo CLT do grupo Santander até
**abril/2027**. Assumir cargo estatutário em PJ analista credenciada é conflito maior que
gravar vídeo, não menor — o mesmo motivo que já suspendeu este repositório. **O
credenciamento só é protocolado depois de abril/2027**, e a validação comercial roda
independente disso.

**Documentos gerados:** `../../docs/BUSINESS_MODEL_CANVAS.md` e
`../../docs/BACKLOG_CREDENCIAMENTO_CNPI.md`.

**Pendências abertas por esta decisão:** P16 (percentual societário), P17 (os R$ 2.000/mês
são custo total ou incremento sobre os R$ 832), P18 (quem é o analista substituto do
art. 11), P19 (segregação física de instalações, art. 16, IV, numa operação domiciliar).

> As leituras da Res. CVM 20 e do manual da APIMEC aqui vêm do texto normativo, não de
> parecer jurídico. Validação por advogado de mercado de capitais precede qualquer
> alteração de contrato social.

---

## D23 — O vídeo nunca recomenda. Só o produto.

**Correção da D22, feita ainda em 06/09/2026.** A D22 registrou que a proibição de dizer
COMPRA e VENDA cairia com o credenciamento. **Isso está certo para o produto e errado para
os vídeos.**

**O que a norma diz.** O art. 13, V veda ao analista participar de esforços de venda e de
angariação de clientes — mas o caput do inciso limita a vedação a atividade *relacionada a
oferta pública de distribuição de valores mobiliários*. Vender a própria assinatura de
análise não é distribuição. Além disso, o **§2º do art. 13** abre exceção expressa para
atividade educacional, sob três condições:

1. o analista utilize relatórios **sem indicação de recomendação**;
2. não se comunique com investidores na presença de pessoa ligada à área de distribuição;
3. a pessoa jurídica mantenha registro escrito dos investidores.

**Decisão.** A regra da `../marketing/estrategia/LINHA_EDITORIAL.md` §2 — nunca dizer compra
ou venda em vídeo — **é permanente**. Ela apenas troca de fundamento: hoje vale porque o Ivan
não é analista; depois do credenciamento passa a valer porque a exceção educacional exige
conteúdo sem recomendação. **O vídeo ensina e capta; o produto, na área logada, recomenda.**

**Consequência para o papel do sócio.** O sócio CNPI participa dos vídeos e do planejamento
da trilha didática (ver `../../docs/BUSINESS_MODEL_CANVAS.md` §6.1). Como analista pessoa
natural credenciado (art. 3º, I), ele pode falar de mercado com autoridade que o Ivan não
tem — **e isso vale desde a primeira gravação, sem esperar o credenciamento da PJ.** É o
único componente da sociedade que produz efeito imediato.

**Risco novo (R6e):** basta o sócio dizer "eu compraria" numa gravação para quebrar a
condição do §2º. A auditoria independente da **D14** passa a ser obrigatória também nos
vídeos com o sócio — e com atenção específica a fala improvisada, que é onde o roteiro
auditado não protege.

> Leitura do texto normativo, não parecer jurídico. Confirmar com advogado de mercado de
> capitais **antes da primeira gravação com o sócio**, não antes do credenciamento — porque
> a gravação vem primeiro.

---

## D24 — Duas empresas: software separado de análise

**Decisão do Ivan, 06/09/2026.** A Inavan Serviços continua sendo a **empresa de software**,
100% dele, e abriga também os outros projetos fora do mercado financeiro. A atividade de
análise vai para uma **PJ nova e dedicada**, credenciada na APIMEC, com o sócio CNPI. A
Inavan **licencia o motor Veredito** para essa PJ.

**A norma permite as duas estruturas.** O art. 11 exige que a PJ tenha *"em seu objeto social
a atividade de análise de valores mobiliários"* — **incluir**, não ser exclusiva. E o
art. 16, IV só exige segregação física *quando a PJ exercer outras atividades que possam
ensejar conflito de interesses*; desenvolver software não é uma delas. Ou seja: uma empresa
só passaria. **A separação é escolha de negócio, não imposição regulatória.**

**Prós da separação** — a PJ credenciada fica sob supervisão da APIMEC, visita técnica e
obrigação de publicar suas regras internas na internet (art. 16, II), e não há motivo para os
outros softwares morarem dentro disso; o sócio CNPI não vira sócio dos outros projetos; o
passivo de um negócio não alcança o outro; o motor continua 100% do Ivan; e o licenciamento
vira uma **segunda fonte de receita**, indo para a empresa que é inteiramente dele.

**Contras** — custa ~R$ 500/mês a mais (segunda contabilidade), sobe o break-even de 26 para
35 assinantes, e cria um contrato entre partes relacionadas que precisa de preço de mercado
documentado, sob pena de ser lido como distribuição disfarçada de lucro.

**Decidiu-se separar.** O custo é conhecido e pequeno; o emaranhado societário que a
alternativa cria não é reversível barato.

**Efeito sobre a P16.** A pergunta deixa de ser "quanto do Veredito eu dou" e passa a ser
"quanto da casa de análise". Como o motor não entra na mesa, a divisão pode chegar perto da
paridade sem que o Ivan perca o ativo que construiu.

**Efeito possível sobre o cronograma (a confirmar).** Ser **quotista não administrador** da
PJ de análise é um conflito bem menor com o vínculo Santander do que ser diretor estatutário
dela. Se um terceiro assumir o compliance (art. 11, §3º exige pessoa distinta do analista),
parte do cronograma da D22 pode antecipar. **Não é conclusão** — é pergunta para o advogado e
para o compliance do banco (P21).

**Pendências novas:** P20 (honorários advocatícios e de constituição, nunca cotados), P21
(diretor de compliance antes de abr/2027), P22 (valor do contrato de licenciamento).

---

## D25 — Correção: os R$ 2.000 da alteração contratual são custo único

**Erro corrigido em 06/09/2026, mesma sessão.** A primeira versão do
`../../docs/BUSINESS_MODEL_CANVAS.md` tratou os R$ 2.000 da alteração do contrato social como
**despesa mensal**. É **pagamento único**. Isso inflava o custo em ~R$ 1.700/mês e
contaminava break-even, cenários e a exposição pessoal do Ivan.

| | Antes (errado) | Corrigido |
|---|--:|--:|
| Custo mensal | R$ 2.832 | R$ 2.118 (duas PJs) |
| Cota do Ivan | R$ 1.416 | R$ 1.059 |
| Exposição anual | R$ 16.992 | R$ 12.710 |
| Break-even (mix 60/30/10) | 46 | 35 |
| Cenário moderado | −R$ 10.120, break-even no mês 10 | −R$ 4.056, break-even no mês 7 |

**Lição, que já é a terceira vez neste repositório:** número herdado de conversa vira premissa
silenciosa. O `BUSINESS_CASE.md` §11 existe justamente para listar premissas que, se erradas,
mudariam a recomendação — e esta mudou. Toda estimativa que entra num documento financeiro
precisa dizer, na mesma linha, se é **mensal ou única**.

**P17 encerrada.**

---

## D26 — A estrutura "ferramenta + CNPI autônomo" não passa. Achado que fecha a questão.

**Hipótese testada em 06/09/2026 (proposta do Ivan).** Manter o Veredito como **ferramenta**
da Inavan; o analista CNPI, credenciado como pessoa natural autônoma, seria quem
disponibiliza a recomendação ao usuário; a supervisão da CVM/APIMEC recairia **só sobre ele**;
ele receberia parte do lucro e dividiria o custo. Vantagem óbvia: sem alteração de contrato
social, sem os R$ 2.000, sem segunda empresa, e custo mensal caindo para ~R$ 1.157.

**Por que parecia funcionar.** O art. 1º define o analista como quem *elabora* relatórios
destinados à distribuição — o verbo é "elabora", não "distribui". A leitura de que a
credencial acompanha o autor, e não o canal, é textualmente defensável.

**Por que não funciona.** O **Ofício nº 004/2025/SSA/APIMECBRASIL**, de 04/11/2025, trata
exatamente disso e rejeita a interpretação, em três passagens:

> *"toda empresa (CNPJ) que pretenda ofertar, distribuir ou comercializar Conteúdos de
> Análise, ainda que por meio de analistas autônomos contratados, deve obter previamente o
> credenciamento"*

> *"A interpretação de que a autoria técnica do relatório é do analista autônomo e, portanto,
> dispensa o credenciamento da pessoa jurídica, é equivocada"*

> *"O analista de valores mobiliários – Pessoa Física deve se abster de participar, direta ou
> indiretamente, de estruturas que possam configurar o exercício irregular da atividade de
> análise"*

O credenciamento de pessoa natural autônoma vale para quem atua **sem intermediação de
qualquer CNPJ, marca, plataforma ou estrutura institucional** — o oposto do Veredito.

**Consequência prática, e é a mais séria:** a estrutura não expõe só a Inavan. Expõe também o
analista, que é expressamente advertido a se abster. **Um bom candidato a sócio vai recusar** —
e quem aceitar provavelmente não leu o ofício, o que é pior sinal ainda.

**Decisão:** descartada. A PJ que distribui **precisa** ser credenciada. Isso torna o custo
único da alteração contratual inevitável em qualquer desenho viável.

**Reabre a comparação entre as duas estruturas que passam:**

| | A'' — Inavan credenciada | B — duas PJs |
|---|---|---|
| Custo mensal | **R$ 1.618** | R$ 2.118 |
| Custo único | ~R$ 2.000 | ~R$ 2.500 |
| Break-even (mix 60/30/10) | **26 assinantes** | 35 |
| Exposição anual do Ivan | **R$ 9.710** | R$ 12.710 |
| Contabilidades | **uma** | duas |
| Sócio CNPI entra nos outros softwares do Ivan | **Sim** — mas hoje eles não existem como negócio | Não |

**Recomendação: A''.** A Inavan passa a ser a casa de análise, e os outros projetos de
software saem para uma empresa nova **quando existirem** — hoje eles são planos, não
negócios, e não há valor a proteger. É mais barato, é uma contabilidade só, e adia a segunda
empresa para o momento em que ela se justificar sozinha. Proteção contratual: objeto social
restrito e cláusula prevendo que novos negócios ficam fora da sociedade.

> Leitura de ofício de autorregulação e do texto normativo, não parecer jurídico. Este achado
> em particular **precisa** de confirmação com advogado de mercado de capitais, porque é ele
> que determina se existe negócio.

---

## D27 — O guia "Rituais" dos 66 indicadores fundamentalistas

**Sessão de 07/12/2026.** Nasceu `marketing/producao/recursos/RITUAIS_INDICADORES_FUNDAMENTALISTAS.md`:
guia **"sem economês"** do produto técnico, em paridade total com o catálogo do app
(66 verbetes fundamentalistas). Cada verbete traz, nesta ordem: **Plano** em que está,
**Família**, **Bom para** qual objetivo, **O que é**, **Na vida real** (3 exemplos —
favorável / neutro / desfavorável — de assuntos bem diferentes), **Pegadinha**.

**Convenções fixas do guia:**

- "screener" nunca — a tela se chama **Lista de Ativos**, ordenada por padrão por
  **Consenso Fund.**; toda coluna ordenável.
- Termos **favorável / desfavorável** (nunca compra/venda) e disclaimer de
  não-recomendação em todo verbete que vire vídeo.
- Bloco "solvência/insolvência" no topo da seção 1 (insolvente ≠ prejuízo), verbete
  do Altman reescrito, bloco "Três palavras de balanço" (EBITDA, Patrimônio Líquido,
  Caixa).
- Subseção "A régua setorial" descreve a cascata do app: **indústria → setor → tipo →
  escala padrão → sem régua**; só par com massa (≥ 5 ativos) vira régua; `'outros'`
  ou vazio = **sem indústria** (faixa inutilizável, não erro).

**O guia espelha os planos do app como estavam em 07/12.** O Básico passou a ter
17 fundamentalistas (o rebalance da sessão, ver `veredito-api/docs/planos.md`).
Fechamento em aberto (P23/P24): o tier do CAGR de 3 anos e os apelidos de liquidez.

---

## D28 — Dois pontos de confirmação que o guia não resolve sozinho

**Ambos são [A CONFIRMAR] — dependem do Ivan.**

**P23 — CAGR de 3 anos: Profissional ou Completo?** O verbete do guia diz
Profissional; **as quatro fontes de verdade dizem Completo** — `plano.py`
(`veredito-api`), o espelho `indicadoresPorPlano.ts` (front), a ficha rápida do guia
própria (linha "CAGR 3 anos → C") e os docs da api. Ou seja, só o verbete está fora
do passo. **Recomendação: alinhar o verbete ao Completo** — é uma linha, sem mexer em
código, front nem docs. Só se o Ivan quiser que a *decisão de produto* seja
Profissional é que isso vira rebaixamento real (muda `plano.py` + front + docs + guia
e exige revalidar o espelho). O CAGR de 1 ano é Profissional em todas as partes —
consistente.

**P24 — Apelidos dos dois indicadores de liquidez do Básico.** Proposta do guia:
`liquidez` → **"Liquidez Absoluta"** (mede R$/dia, o negócio em valor) e
`giro_negociacao` → **"Liquidez Relativa"** (mede o giro sobre o float disponível,
relaciona o movimento ao tamanho da base). **O código (`liquidez`, `giro_negociacao`)
não muda** — muda só o rótulo de exibição em `nomesIndicadores.ts` (front, linhas 49
e 52) e no guia. É um **contrato em transição**: os dois nomes coexistem, o antigo
sinalizado como legado, não apagado.

**Nota de calibragem (fecha a pergunta "usa número mágico?").** A régua setorial em
si **não** usa número mágico: o que posiciona o ativo são percentis P10/P50/P90
recomputados do próprio grupo. Os números fixos existem **só na camada de
último recurso** — quando o grupo não tem massa (≥ 5) nem faixa setorial, o
indicador cai numa escala fixa calibrada na BVMF (ex.: `liquidez` → R$ 1M–50M/dia
para ação; sem escala e sem régua, grava o valor com direção e convicção zero).
É *fail-soft*, não *fail-fast* (decisão de 27/09, mantida): prefere registrar sem
opinião a quebrar o cálculo.

**Resolução de 08/12/2026 (Ivan).**

- **P23 → manter em aberto.** O tier do CAGR de 3 anos não é decidido agora: o
  verbete do guia **fica em Profissional** (a ficha rápida, "CAGR 3 anos → C",
  continua como a ressalva) até o tier ser escolhido. Enquanto aberto, o verbete e a
  ficha rápida estão em desacordo **de propósito**; o guia só vira Completo se a
  decisão vier. Por enquanto, Profissional no verbete, Completo na ficha.
  > **Consequência prática conferida em 10/12/2026:** é o **verbete** o outlier, não a ficha.
  > `plano.py` libera **Básico 17 · Profissional 28 · Completo 21**, e a ficha rápida bate com ele
  > família por família; somando os verbetes sai 17/29/20. As ondas do backlog e as contagens dos
  > planos seguem **o código** — ver D32 §3.
- **P24 → a documentação reflete o código; os projetos (front e back) são a fonte da
  verdade.** Os apelidos "Liquidez Absoluta" / "Liquidez Relativa" **não foram
  aplicados** — o front continua com `liquidez: 'Liquidez'` e
  `giro_negociacao: 'Giro de Negociação'` (`nomesIndicadores.ts` l.49 e l.52), e o
  guia usa os nomes que o código tem hoje. Ficam **registrados como proposta**, não
  como fato. O que mudou foi o **lado docs**: `veredito-api/docs` (planos, PRD,
  DESIGN_CALIBRAGEM, ESPECIFICACAO, indicadores-tecnicos) agora espelha o
  `plano.py`; o espelho do front `indicadoresPorPlano.ts` ainda diverge em 11
  fundamentalistas + `mfi` (técnico) — **sincronização de código pendente no front,
  não de docs.**

---

## D29 — Não haverá analista CNPI. O critério é do usuário.

**Decisão do Ivan, 08/12/2026.** O credenciamento CNPI **não é mais necessidade do
produto**. A recomendação deixa de depender de um analista credenciado: ela vem das
**definições do próprio usuário/investidor** — critérios e metas que ele estabelece,
aplicados por **processos determinísticos** do Veredito. A plataforma não opiniona sobre
o ativo; executa o critério que o usuário declarou.

**O que essa decisão derruba** (todos registrados, todos sem efeito a partir de hoje):

| Documento / decisão | O que perde o fundamento |
|---|---|
| **D22** | O propósito de credenciar a PJ e falar COMPRA/VENDA por autoridade de analista. O gate "até a concessão" não existe mais |
| **D24** | A segunda PJ dedicada à análise e o licenciamento do motor para ela |
| **D26** | A comparação A'' vs B (custo mensal, break-even, exposição) — nenhuma das duas estruturas será montada |
| `../../docs/BACKLOG_CREDENCIAMENTO_CNPI.md` | O épico inteiro: fila de revisão, `RecomendacaoCandidata`, `DecisaoAnalista`, `RelatorioAnalise`, semáforo pós-revisão |
| `../../docs/RISCOS_SEM_CNPI_POS_DEMISSAO.md` | A pergunta de origem ("quais os riscos de sair sem parceiro CNPI") deixa de ser a pergunta do projeto |
| `docs/COMPARATIVO_ESTRUTURAS.md`, `docs/decks/deck-sociedade.js` | Desenhos societários construídos sobre o sócio CNPI |
| P16, P17, P18, P19 | Encerradas como **sem efeito**, não como respondidas |
| Cronograma Santander (abril/2027) | Era o bloqueio de *protocolar o credenciamento*. Sem credenciamento, o bloqueio some |

**O que continua valendo, e por outro motivo:**

- **D23 permanece.** O vídeo **nunca** recomenda — essa regra é permanente e não dependia
  do credenciamento; dependia da exceção educacional do art. 13, §2º. Ela passa a ser a
  *única* regra regulatória ativa na trilha de conteúdo.
- **Regra 1 do `CLAUDE.md`** (favorável / desfavorável, nunca compra/venda) continua no
  conteúdo. No produto, a palavra do Ivan decide se o rótulo textual volta a ser exibido.

**Onde a decisão ainda não está fechada no código** — ❓ *pendente de validação do Ivan:*

1. **O rótulo retido no front.** `veredito-front/docs/PRD.md` registra que a rota `/analise`
   não exibe o rótulo textual e que a classificação está "deliberadamente retida da
   interface **até haver analista CNPI responsável**". Essa justificativa caducou hoje.
   Decidir: liberar o rótulo ou manter a retenção por outro motivo (o veredito passa a ser
   derivado do critério do usuário, não da autoridade de um analista).
2. **P8 vira o caminho crítico.** "O app vai ganhar perfil com objetivo, prazo e tolerância
   a risco?" estava aberta como pendência de módulos do curso. Sem analista, ela é o
   mecanismo que produz a recomendação: se o perfil não existir no produto, o critério do
   usuário não tem onde ser declarado. É a pendência mais importante desta decisão.
3. **A fronteira já existe no código e precisa ficar explícita.** O front já opera
   `COMPRA`/`VENDA` em `src/lib/ordens/` (`validacao.ts`). Isso é ordem do usuário, na
   carteira dele — não a plataforma recomendando. A distinção precisa estar escrita na linha
   editorial e nos termos de uso, porque é ela que sustenta o argumento.
4. **Confirmação jurídica permanece recomendada, e agora é barata.** A leitura do Ofício
   APIMEC 004/2025 em D26 tratava de *distribuir análise*. "O critério é do usuário e o
   processo é determinístico" é uma posição mais forte que a blindagem por vocabulário que a
   própria D22 considerava frágil — mas é argumento, não parecer. Uma consulta pontual a
   advogado de mercado de capitais fecha a questão sem nenhum gasto de credenciamento na mesa.

**O que destrava imediatamente:** o gate comercial de 90 dias deixa de ser "validar antes de
gastar ~R$ 2.832/mês com credenciamento" e passa a ser só validar cobrança. Caem os custos
de credencial, a contabilidade adicional e o custo único de alteração contratual; o
break-even volta a ser o da estrutura única.

---

## D31 — A coluna B.A.S.E. sai do produto. Estabilidade passa a ser indicador medido.

**Decisão do Ivan, 08/12/2026.** Remove-se do Veredito a coluna "B.A.S.E." do
`/screener`, o rótulo **"Menor risco"** e o filtro `somente_base` do contrato
(`GET /carteira/analise` e `/api/screener`). Não há substituto com nova marca: a
ideia passa a ser lida pelos indicadores que já existem no catálogo
(`amplitude_anual`, `beta`), liberados ao plano como qualquer outro.

**Por que remover e não renomear:**

| Problema | O que estava errado |
|---|---|
| **Não media o ativo** | `ClassificadorSetorBase` era casamento de **texto** de `setor`/`industria` vindo do provedor. Um FII de tijolo entrava na letra "S" pelo rótulo, não por qualquer comportamento de preço |
| **Nomenclatura de terceiro** | "B.A.S.E." é marca de um método de terceiros. Regra do projeto: nenhuma marca de método no produto nem no conteúdo |
| **Afirmação de risco sem base** | "Menor risco" é a fraqueza de conformidade mais direta que o app tinha: um selo de risco derivado de um rótulo de setor. Viola a regra de que métrica mede compreensão e uso, nunca risco do usuário |
| **Filtro que escondia tudo** | `somente_base` deixava passar 1 de 314 ativos na base atual |
| **Docs divergiam do código** | A documentação dizia `somente_base` default `true`; o código era `False`. A remoção encerra a divergência em vez de sincronizá-la |

**O que isso muda na trilha de conteúdo:**

1. **`marketing/producao/recursos/RITUAIS_INDICADORES_FUNDAMENTALISTAS.md`** listava
   B.A.S.E. entre as colunas clicáveis da tabela. Corrigido — a lista agora é
   preço, setor, indústria, consenso técnico e convicção.
2. **"Estabilidade" passa a ser ensinada com número, não com letra.** O gancho
   educacional que a coluna pretendia atender (`amplitude_anual`, `beta`) é
   mensurável e tem fórmula visível — que é exatamente o padrão que D29 fixou:
   critério do usuário aplicado a dado medido, não selo dado pela plataforma.
3. **Material gravado antes desta data** que mostre a tabela com a coluna ou cite
   "menor risco" precisa de regravação ou de aviso na descrição. Verificar antes de
   publicar qualquer vídeo do `/screener`.

**Contraponto registrado:** ao remover, o usuário perde um atalho de triagem
("setores tradicionalmente defensivos"). A alternativa aceita é o usuário ordenar
por `amplitude_anual`/`beta` — mais lento e exige que ele saiba o que procura. É o
trade-off coerente com D29: o produto devolve o critério ao usuário em vez de
entregar uma letra pronta.

---

## D32 — A Série dos Indicadores: um vídeo por indicador, independente, com o nome do app

**Sessão de 10/12/2026.** O Ivan trouxe `docs/temp/` (contexto do criador, ritual de 9 blocos,
tabelas de tempo 5 min / 2 min e um banco de micro-negócios) e dois roteiros de exemplo
(liquidez, ROI/ROIC). O material foi **convertido em plano**, não copiado:

| Nasceu | Onde |
|---|---|
| Plano editorial da série (ritual, metas, nomenclatura, ondas, produção, métricas) | `../marketing/estrategia/SERIE_INDICADORES.md` |
| Backlog dos 66 vídeos, em 3 ondas pelo plano que libera o indicador | `../marketing/VIDEOS/BACKLOG_INDICADORES.md` |
| Banco de exemplos do bloco 5, com as profissões novas | `../marketing/producao/recursos/BANCO_EXEMPLOS_MICRONEGOCIOS.md` |

**Nenhum roteiro de indicador foi escrito.** O plano é o entregável desta sessão.

### 1. Vídeo independente, não episódio

**Contradição.** `docs/temp` manda "nunca cite episódio anterior ou próximo";
`ESTRATEGIA_SERIE.md` e a cadeia de ganchos do `BACKLOG.md` mandam todo vídeo prometer o seguinte.

**Decisão do Ivan:** independência. **Motivo produto:** haverá link do vídeo em cada indicador na
tela do app — a pessoa chega pelo indicador que escolheu, em qualquer ordem.

**Consequência assumida:** a promessa de "próximo episódio" não é cumprível por esta série, e a
continuidade passa a vir de **previsibilidade do ritual** (mesmos 9 blocos, sempre) e das
playlists por família. O gancho final nomeia **indicadores irmãos pelo nome**, não o próximo
vídeo publicado. `ESTRATEGIA_SERIE.md` continua valendo para os demais vídeos da Trilha A.

**Risco registrado:** a retenção por playlist é hipótese, não fato. Se a série publicar e as
playlists não segurarem, a exceção é revisada com número (métricas em `SERIE_INDICADORES.md` §9).

### 2. Nome do indicador é o da tela do app

`docs/temp` usa nomes que não existem no catálogo: **ROI**, "giro de estoque", "sazonalidade",
"receita recorrente", "capital parado/estoque obsoleto". Ficou decidido **mapear para os nomes
do app** (tabela em `SERIE_INDICADORES.md` §4): ROI → **ROIC** (o roteiro `docs/temp/02-roi-roic.md`
é refundido no vídeo do ROIC, com "ROI" apenas como escada de linguagem); giro de estoque →
**Giro do Ativo**; sazonalidade e receita recorrente → **Previsibilidade de Lucro** e
**Regularidade no Intervalo de Dividendos**.

**Regra fixada:** indicador sem verbete no catálogo **não vira vídeo desta série**. Conceito que
vale (ex.: sazonalidade) pode virar vídeo da Trilha A fora da série, marcado como conceito —
nunca como filtro do app. Isso protege a regra de não prometer o que o produto não tem.

Também corrigido no plano: **Liquidez Corrente e Liquidez Seca** pertencem à família
**Endividamento e Solvência**, não a "Liquidez" (a família Liquidez e Negociação trata de
entrar e sair, e não de balanço).

### 3. Escopo: planejar os 66, gravar em 3 ondas pelo plano

Onda 1 = Básico (17) · Onda 2 = Profissional (28) · Onda 3 = Completo (21, com as Notas
Compostas por último porque elas agregam as outras famílias). **Por onda pelo plano:** um vídeo
de indicador que a pessoa não tem na tela gera frustração, não conversão. As contagens são as do
código (`PLANO_MINIMO_POR_INDICADOR_FUNDAMENTALISTA` em `plano.py`: 17/28/21), conferidas em
10/12/2026. **Única divergência conhecida:** o CAGR de 3 anos — o verbete do guia diz Profissional (tier
em aberto, D28 · P23), o código libera no Completo; o backlog segue o código e coloca o vídeo na
onda 3, porque é o que o assinante encontra na tela. Se P23 fechar como Profissional, o vídeo sobe
para a onda 2.

### 4. O passo 3 existe, e o limite dele é técnico (não é ausência de backtest)

`docs/temp/00-contexto.md` descreve o passo 3 como "simular em 5 anos os indicadores que
acertaram mais (backtest)". Conferido contra o código em 10/12/2026, **a simulação existe**:
tela **Simulação** (`/simulacao`), `front /api/backtest/carteira` → `api POST /backtest/carteira`
(janela 1–5 anos, aportes, taxas e IR simulados, extrato com os indicadores que acionaram cada
ordem) e variante pública `/api/publico/backtest` (até 4 ativos, onboarding).

**A decisão não é calar o backtest — é não se apropriar dele indevidamente.** A simulação é
acionada pelos **indicadores técnicos** escolhidos pelo usuário; o indicador fundamentalista não
entra na máquina de decisão dela. Por isso o vídeo desta série pode apontar para a tela, mas
**não pode** dizer "testei este indicador em 5 anos" nem "backtest do ROE": isso atribui ao
fundamentalista um teste que o produto faz só com o técnico (coerente com D29 — o fundamentalista
forma a carteira, o técnico trata do momento).

**Achado reportado (não corrigido aqui):** `produto/PRD.md` §4.8 ainda marca o backtesting como
"backlog — não implementado", e o roadmap repete "Não será implementado agora". O código
implementa — divergência doc × código. `produto/` é somente leitura neste repositório: a
correção é do lado técnico e **depende do aval do Ivan**.

### 5. Trilha A com função de ativação — exceção estreita a D1

A série é canal aberto (aquisição) mas ensina a escolher **o que** a tela mede (ativação). Não
consome a numeração `01..16`, não tem aula/Bloom/CH, e não substitui as aulas 6–10. Registrado
em `SERIE_INDICADORES.md` §7 e no `marketing/estrategia/README.md`.

### 6. `docs/temp/` vira referência, não fonte

Os três arquivos passam a ser **matéria-prima a converter**, e o nome fictício do app neles
("XPTO"), o campo "Plano: `[a definir]`" e a palavra "screener" **não** migram para nenhum
roteiro. `[A CONFIRMAR]` com o Ivan: apagar `docs/temp/` depois de converter os três drafts, ou
mover para arquivo morto. Enquanto existir, ele fica sinalizado no plano como não-canônico.

### 7. O que ficou sem vídeo, e por escrito

As metas **M7 (dólar/inflação)** e **M8 (valores pessoais)** existem como objetivo do
espectador, mas **nenhum indicador do catálogo as atende hoje**. Ficam sem vídeo. Não prometer
em conteúdo é mais valioso do que cobrir a lacuna com conceito solto.

### 8. Achados reportados (nada corrigido nesta sessão)

| Achado | O que é | Onde decidir |
|---|---|---|
| **PRD §4.8 × código** | O PRD marca backtesting como "backlog — não implementado"; o código implementa (`/simulacao`, `/api/backtest/carteira`, `ExecutarBacktestCarteiraUseCase`). O plano da série passou a tratar o passo 3 como existente e limitado ao técnico | `produto/PRD.md` é somente leitura aqui: corrigir no lado técnico, com aval do Ivan |
| **Preço dos planos** | `produto/PRD.md` §4.6 (alteração ainda não commitada) traz Básico **R$ 49,90** · Profissional **R$ 79,90** · Completo **R$ 89,90**; `docs/BUSINESS_CASE.md` e D11 constroem toda a conta de caixa sobre **Básico R$ 19,90** | É divergência de *documento*, não de vídeo (regra 9 proíbe preço em voz alta). Antes de qualquer material que afirme "o plano X custa Y", confirmar qual preço está no checkout hoje (Asaas/banco é a fonte) |
| **Espelho do front** | Carregado de D28: `indicadoresPorPlano.ts` ainda diverge do `plano.py` em 11 fundamentalistas + `mfi` | Pendência de código no `veredito-front`, não deste repositório |
| **Matriz de recursos do PRD × `plano.py`** | A matriz da §4.6 (alteração ainda não commitada) diz que o **Básico** tem "20 fundamentalistas de 1ª passada" e lista **ROIC** e **Amplitude** no Básico. O código dá **Básico 17**, **ROIC = Completo**, **Amplitude Anual = Profissional**, e a matriz não menciona ~15 fundamentalistas (Regularidade do Intervalo/Valor, Intervalo entre Dividendos, Taxa de Retenção, Carga Tributária, Intensidade de Capital Humano, Dependência de Capital de Terceiros, Liberdade de Negociação, Volume, Movimentação, EV/FCF, CAGR 1a/3a/5a, Vacância) | A fonte da verdade do tier é `plano.py`. **A ficha dos 66 roteiros segue o código, não a matriz do PRD.** Conferido linha por linha em 10/12/2026: família e tier dos 66 verbetes batem com o código; só o verbete do CAGR de 3 anos diverge (P23, aberto) |

O plano da série **não depende** de resolver as duas primeiras linhas: as ondas usam o tier que o
`plano.py` libera, e nenhum vídeo diz preço.

---

## D33 — O bloco de exemplo compara dois negócios, nunca o mesmo negócio em dois anos

**Sessão de 11/12/2026 (correção do Ivan sobre os dois roteiros escritos).**

**O que estava sendo feito.** O ROE comparava a mesma Ana em dois anos (35% → 5%) e a Margem
Operacional comparava a mesma Duda em três estados (30% → 40% → 10%). Nos dois, a variável que mudava
entre os casos era o **ano**.

**Decisão:** os casos comparados no bloco 5 são **dois negócios diferentes com o mesmo ponto de
partida** — a mesma máquina ou cozinha, o mesmo capital, a mesma venda, os mesmos custos de operar.
Muda só a **gestão**.

**Por quê:** o indicador existe para medir o que a gestão faz com o capital; se a variável é o ano, o
vídeo termina medindo calendário, e o espectador atribui ao indicador uma coisa que o mercado fez. A
comparação também deixa de ser justa: um caso barato contra um caso caro não prova nada sobre o número
que o vídeo está ensinando.

**Consequência de escrita (vale para os 64 roteiros seguintes):** a mudança de **preço de mercado**
— commodity, fornecedor, concorrente que chega — sai do bloco 5 e vai ao bloco 7, falada como mercado.
O bloco 5 compara gestão; o bloco 7 compara sorte de preço. Cada bloco mede uma coisa só. A **armadilha**
obedece à mesma regra: é o mesmo personagem do bloco 5, no mesmo ano, com uma única coisa trocada (a
origem do dinheiro, ou o preço do insumo).

**Três outras correções da mesma sessão, fixadas como convenção da série** (`SERIE_INDICADORES.md` §6
e skill `roteiro-video`):
1. O bloco 2 diz que a escolha dos indicadores **define as prioridades** da tela; o subtexto "nem todo
   indicador serve todo objetivo" **não é falado**.
2. O caso desfavorável admite **duas leituras** na fala (ano ruim **ou** donos ainda aprendendo o
   negócio) e o vídeo diz que o indicador não distingue as duas — cartela recorrente
   `MEDE O RETORNO · NÃO O MOTIVO` / `MEDE A FATIA · NÃO O MOTIVO`.
3. "Comparação contra os pares" é definida no próprio bloco: **pares ≠ concorrentes** (empresas
   parecidas, de estrutura de custo parecida).

**Consequência nos dois roteiros:** ROE reescrito como **Catarina × Bruno** (35% × 5%; armadilha da mesma
Catarina no mesmo ano → `1.000 ÷ 1.000 = 100%`, com o juro de R$ 400 descontado do lucro); Margem
Operacional reescrita como **Duda × Léo** (30% × 20%; o caso 10% sai do bloco 5 e o 30% → 40% do cacau
sobrevive só no bloco 7). O aviso "1 ano não é tendência" deixou de ser falado e virou cartela — dizê-lo
em voz alta reintroduziria "ano" como variável no bloco que acabou de bani-la.

**Risco registrado:** a regra exige que cada exemplo seja escrito em **dupla**, e a tabela §3 do banco
de exemplos hoje sugere um negócio por indicador. Ao escrever cada roteiro, escolher o par e registrar a
dupla no §4 — já há uma colisão sinalizada (o bolo de pote está reservado à Margem Operacional e
reaparece sugerido para Crescimento do Lucro e DCF).

---

## D34 — Consolidação de correções de 11/12/2026

**Sessão de 12/12/2026.** Registro consolidado das correções editoriais e técnicas fornecidas pelo Ivan.

### 1. Tier do CAGR 5 anos

**Decisão:** `dividend_cagr_5a` → **Plano Profissional** (não Completo).

| Fonte | Antes | Depois |
|---|---|---|
| `plano.py` | COMPLETO | ✅ Profissional |
| `indicadoresPorPlano.ts` (front) | COMPLETO | ✅ Profissional |
| `RITUAIS_INDICADORES_FUNDAMENTALISTAS.md` (verboete) | Completo | ✅ Profissional (marcado como `[A CONFIRMAR]` na ficha rápida) |

**Arquivos alterados:**
- `veredito-api/src/veredito/adapters/inbound/api/auth/plano.py` — tier corrigido
- `produto/PRD.md` — matriz de recursos atualizada (CAGR 5a → Profissional)

### 2. Nomes dos planos na tela

**Decisão:** Usar **Básico / Profissional / Completo** na tela do app (código: BASICO / PROFISSIONAL / COMPLETO).

- "Gratuito" foi removido do frontend (6 ativos fixos são do Básico).
- "IA" foi renomeado para "Completo" em 08/12 (D29 confirma: não há analista CNPI).

**Status:** ✅ Já implementado no frontend (`src/lib/planos/dados.ts`).

### 3. Preço checkout

**Decisão:** Preço Básico = **R$ 49,90** (mensal) / R$ 499 (anual).

Fonte canônica: `produto/PRD.md` §4.6 e Stripe (`vereditoinvest.com.br`).
- ✘ Nenhum vídeo deve dizer preço em voz alta (regra 9).
- O vídeo diz "Básico" (plano) mas não "custa R$ X".

### 4. Amplitude Anual tier

**Decisão:** `amplitude_anual` → **Profissional** (não Básico).

**Arquivos alterados:**
- `veredito-api/src/veredito/adapters/inbound/api/auth/plano.py` — já estava correto
- `veredito-front/src/lib/planos/indicadoresPorPlano.ts` — já está correto
- `produto/PRD.md` — matriz de recursos atualizada (removido do Básico)

### 5. Apagar `docs/temp/`

**Status (atualizado 12/12/2026):** reduzido de 3 para 2 arquivos.

| Arquivo | Situação |
|---|---|
| `00-contexto.md` | **Apagado.** O conteúdo útil (banco de micro-negócios) já está consolidado em `BANCO_EXEMPLOS_MICRONEGOCIOS.md`; o resto é pré-história do produto (o "app XPTO" de swing-trade). `RASCUNHOS_ORIGINAIS.md`, cópia dele em `marketing/estrategia/`, apagado junto. |
| `01-liquidez.md` | **Draft vivo.** Falta converter ao formato canônico de 2 colunas quando `IND-F2-01-LIQUIDEZ` entrar na fila de escrita. |
| `02-roi-roic.md` | **Corrigido sob D35 em 12/12/2026** (5 min + 2 min). Falta converter ao formato de 2 colunas quando `IND-F3-16-ROIC` entrar na fila. |

`docs/temp/` permanece até os roteiros correspondentes existirem; depois vai para `_arquivo/`.

### 6. Pendências P23/P24 (atualizado)

- **P23 (CAGR 3 anos):** ✅ **Fechado** — Tier é **Completo** conforme `plano.py` (linha 263). Ficha rápida do guia já reflete isso.
- **P24 (apelidos de liquidez):** Os nomes "Liquidez Absoluta" / "Liquidez Relativa" **não foram aplicados**.
  A documentação reflete o código atual (`liquidez: 'Liquidez'`, `giro_negociacao: 'Giro de Negociação'`).
- **CAGR 5a:** ✅ **Fechado** — `dividend_cagr_5a` → **Profissional** (D34 consolidado).

### 7. Pendências não resolvidas

| Pendência | Status |
|---|---|
| Link vídeo/por indicador | ❓ Verificar se `/video/{indicador}` está implementado no frontend |
| Thumbnails por família | ⏳ Em produção (padrão `ALAVANCADA?` para Rentabilidade) |
| Verificação roteiros screener contra D31 | ⏳ Não aplicado (nenhum screener gravado ainda) |
| Gravação de tela do app | ⏳ Padrão não padronizado (ver nota no ROTEIRO.md) |

---

## D35 — Vídeo educativo não explica o mecanismo do produto. E a calibração de fala era errada.

**Sessão de 12/12/2026.** Duas correções que nasceram da mesma reescrita do
`../marketing/VIDEOS/IND-F3-01-ROE/ROTEIRO.md`.

### 1. O que o app calcula depois do indicador não é conteúdo de vídeo

**Contradição.** O roteiro v1 do ROE ensinava quatro coisas que o produto faz **depois** de medir o
indicador: como o valor vira **direção**, como a **convicção** é calculada, contra quem o ativo é
comparado (**pares** = bolsa → tipo de ativo → indústria → setor) e como a **macroeconomia** entra
no conjunto. Estavam no bloco 6, como se fossem leitura do indicador.

**Contra manter** — essas quatro coisas são o que diferencia o Veredito de uma planilha de
indicadores, e explicá-las em vídeo aumenta a percepção de valor do app.
**Contra revelar** — são exatamente o que um concorrente copia. Um vídeo de 5 min que ensina o
critério de comparação (indústria antes de setor) e a régua de convicção entrega a especificação
funcional do produto, para sempre, sem login, indexável no YouTube. E o público do vídeo não precisa
disso para entender o ROE: ele precisa entender o indicador.

**Decisão:** ensinar **o mecanismo do indicador** (o que mede, como se calcula, quando engana);
**nunca o mecanismo do produto** (direção, convicção, critério de comparação, camada macro).
Registrado como tabela canônica em `../marketing/estrategia/SERIE_INDICADORES.md` §6.1, e como
checklist em `SKILL_NIGHTCAFE_IMAGES.md`. A dúvida que sobra no espectador ("contra o quê?",
"com o quê combina?") é respondida **no app** — o bloco 9 leva a pessoa até lá.

**Consequência editorial derivada:** a régua falada passa a ser **"abaixo / mediana / acima"**, sem
nomear o grupo de comparação. O termo **"Lista de Ativos"** sai da fala — não por sigilo, mas porque
estava **conceitualmente errado**: o indicador entra na **lista de indicadores**; os ativos são
**ranqueados** por eles. "Irmãos" vira **"indicadores complementares"**.

**Subproduto a vigiar:** `IND-F3-02-MARGEM-OPERACIONAL` foi escrito antes desta decisão e contém
convicção, pares, abstenção e "Lista de Ativos". **Precisa ser reescrito antes de gravar.**

### 2. A calibração de 150 ppm não previa a duração real

**Contradição.** A banda declarada era 720–790 palavras a 150 ppm ≈ 4:48–5:16. O roteiro do ROE
tinha **749** palavras — "dentro da banda" — e fechou **6:15** na leitura real.

**Causa.** 150 ppm é leitura corrida. Locução gravada respira, deixa o número do infográfico ser
lido e segura a cartela de lettering: **~120 ppm efetivos**. A régua de escrita media uma coisa e o
estúdio produzia outra, e o erro só aparecia depois de gravado.

**Decisão:** banda recalibrada para **520–640 palavras faladas** ≈ **4:20–5:20 reais**, com as duas
taxas declaradas lado a lado na §6 da série. O roteiro passa a trazer a contagem de palavras **por
bloco** na tabela de *Timing*, e bloco acima do nominal fecha com linha que só o lettering diz.
Medir por bloco **antes** de escrever o texto corrido.

**Densidade como decisão editorial, não como sobra de tempo:** o corte veio de conteúdo que o
público não pediu. O bloco de régua passou de quatro ideias em 45 s para **uma ideia em 20 s**.
A regra nova é essa: **bloco curto carrega uma ideia, nunca três.** É o que o roteiro precisa
respeitar para quem assiste em feed, com a atenção disputada.

**Derivada da mesma calibração:** os tempos da tabela de blocos da série deixaram de ser distribuídos
de cima para baixo e passaram a ser **palavras do bloco ÷ ~120 ppm**, arredondadas a múltiplos de 5 s.
Com isso, bloco 4 (0:40 → 0:25), bloco 5 (1:05 → 1:15) e bloco 9 (0:25 → 0:50) mudam, e cada roteiro
passa a trazer a coluna **palavras/60 s** por bloco — a linha que denuncia o bloco que não cabe na boca.

### 3. "Contra o quê o ativo é comparado?" continua sem resposta no vídeo

A pergunta voltou a aparecer na revisão (dizer "dentro da indústria, depois do setor, depois todos os
ativos do Brasil" resolveria a dúvida do espectador na hora). **Decidido: não entra.** O vídeo mostra a
**lista ranqueada** e a **posição**; o critério que produziu a posição é exatamente o item da §6.1 que a
D35 protege. A resposta existe — na documentação do produto (a cascata está registrada acima, na decisão
da régua setorial) e nos planos pagos — e o bloco 9 é a ponte até ela. Registrar aqui para a pergunta não
reabrir a cada roteiro. Reforçado na linha editorial do canal: `LINHA_EDITORIAL.md` §2 (o mecanismo do
produto entra na lista do que o canal **não** fala) e nova pergunta 4 do teste de publicação.

**Arquivos alterados:** `SERIE_INDICADORES.md` (§3 nota, §6 tabela de blocos e calibração, §6.1 nova,
§6.2 nova, §8 passo de imagens), `IND-F3-01-ROE/ROTEIRO.md` (v2), `IND-F3-01-ROE/IMAGENS.md`,
`docs/SKILL_NIGHTCAFE_IMAGES.md`, `marketing/estrategia/PROMPT_BASE_NIGHTCAFE.md` (novo),
`marketing/estrategia/LINHA_EDITORIAL.md`, `marketing/estrategia/README.md`, `CLAUDE.md`, `.gitignore`.

**Status:** ✅ decidido. ❌ `IND-F3-02-MARGEM-OPERACIONAL` ainda não reescrito.

---

## Pendências que dependem do Ivan

| # | Pergunta | Estado |

---

## D36 — Formato 2 minutos é o padrão definitivo para todos os vídeos da Série dos Indicadores

**Sessão de 12/12/2026.** Após teste com leigo (pessoa que não sabe o que é ROE), o roteiro de 5 min soava como explicação para vender produto. O roteiro de 2 min passa por cima e foca no indicador.

**Decisão:** o **formato 2 minutos (1:40–2:05)** é o padrão definitivo para todos os 66 vídeos da série. O 5 min não será mais produzido como versão canônica.

**Consequências:**
1. Todos os roteiros passam a ser escritos diretamente no formato 2 min, sem versão 5 min intermediária
2. O B3 (exemplo) não usa B-roll de impressora 3D - o lettering sobrevive sem
3. O gancho (B1) não tem armadilha prometida - a armadilha (ROE alto por divida) aparece no B4, sem ser prometida no B1
4. O B5 é fim seco, sem menção ao app (regra 6 permite uma; aqui são zero)

**Calibração de fala:**
- Faixa: **150–160 palavras** (75 ppm) para caber em 2 min
- Silêncio obrigatório: 2-3 s após CADA número
- Cartela fixa B5: \EDUCAÇÃO · NÃO RECOMENDAÇÃO\ (não falada) 6 s

**Novo paradigma: 'Por objetivo':**
A partir do ROE, a categorização no front-end passa a ser **Por objetivo** (não apenas por família). O ROE é o primeiro da família Rentabilidade, mas serve para o objetivo de entender **qualidade de gestão** e **apertos financeiros**. Essa distinção ajuda o espectador a escolher o indicador certo para o que ele quer avaliar.

**Nome do personagem:**
Substituir 'Ana' por alternativa que não crie cacofonia com 'ano'. Usar 'Catarina × Bruno' ou similar.

---

## D37 — O canal abre com uma sessão; a playlist do canal é a sessão, não a família

**Sessão de 20/12/2026.** O `marketing/producao/GUIA_CRIACAO_CANAL_COMPLETO.md` (v1, 24/06/2026)
prescrevia **6 playlists** (SOU OU NÃO SOU · FUNDAMENTOS · COMO USAR · CASOS REAIS · VIESES ·
MERCADO) e 13 roteiros de pessoa. Esse guia é anterior a D1 (duas trilhas), D23/D29 (o vídeo nunca
recomenda, não haverá CNPI), D32 (Série dos Indicadores) e D36 (formato 2 min), e sobreviveu 6
meses porque o `producao/README.md` o mantinha "como referência". Consequência prática: quem
abrisse o canal em 2026-12 pelo guia criaria 6 playlists, quatro delas sem vídeo, e uma playlist
"CASOS REAIS — PETR4/VALE3" que a linha editorial §2 proíbe hoje.

**Decisão:** o canal abre com **uma sessão em produção** e cresce por sessão.

| Sessão | Status | Conteúdo |
|---|---|---|
| **`Escolha de Carteira — fundamentalistas`** | **ativa — criar no dia da primeira publicação** | Série dos Indicadores: onda 1 (Básico, 17), depois Profissional (28) e Completo (21) |
| **`Reversão e Momento — indicadores técnicos`** | planejada — `[A CONFIRMAR]`, criar só quando existir o primeiro vídeo técnico editado | famílias técnicas do app: Tendência · Osciladores e Momentum · Volatilidade · Volume · Estrutura de Preço (Renko) · Sentimento |
| Vieses e erros | candidata, `[A CONFIRMAR]` | depois das duas sessões de indicadores em produção |

**Por que sessão e não família como unidade do canal:**

1. **A família é grouping do app, não promessa do espectador.** "Rentabilidade" nomeia onde o
   indicador mora na tela; o que o espectador procura é *o que eu preciso saber para escolher o que
   medir*. A sessão nomeia a função (montar a própria seleção), a família nomeia a ordem interna.
2. **Playlist vazia é custo de credibilidade.** Seis playlists das quais quatro não têm vídeo
   dizem ao visitante que o catálogo é promessa não cumprida. Uma sessão cheia é lida como canal
   que entrega.
3. **É o que o app aponta.** A tela entrega o vídeo pelo indicador (D32); um nome de sessão é mais
   legível como destino do que nove playlists de família ainda em construção.

**Refinamento de D32 (não revogação):** D32 dizia "playlists por família". Passa a valer: **sessão
= playlist do canal; família = ordem interna da sessão**. Quando a sessão passar de ~15 vídeos
publicados, abre-se a sub-playlist por família (`Escolha de Carteira · Rentabilidade`, …) e a
sessão-mãe passa a listar as sub-playlists — decisão a tomar com número, e registrar aqui.
Roteiros já escritos que dizem "vídeo próprio, na playlist da família" (`IND-F3-02`) leem-se como
"na sessão Escolha de Carteira": o link da descrição aponta para a sessão.

**O que sai do guia v1, e para onde:**

| Item do v1 | Destino |
|---|---|
| 6 playlists | substituídas pelas sessões acima |
| Roteiros de pessoa (TEA, "por que não vendo curso", "Aposta vs Investimento") | zona cinzenta `LINHA_EDITORIAL.md` §3 — um vídeo "quem é o Veredito Invest" quando houver massa crítica, fora de sessão |
| CASOS REAIS (PETR4, VALE3) | **excluído**: análise de ativo real como oportunidade é vetada (`LINHA_EDITORIAL.md` §2) |
| COMO USAR VEREDITO | Trilha B (`plano-de-aulas/`); tutorial de tela no canal é vídeo fora de sessão |
| Templates de título/descrição/tags | `../estrategia/SEO_E_METADADOS.md` + skill `metadados-youtube` |
| Cronograma de 12 semanas, métricas | `FUNIL_CONTEUDO.md` + `KPIS.md` |
| Identidade visual (logo, banner, paleta, tipografia) | **conservada** no novo guia — é o que continua verdade |

**Ação documental:** `GUIA_CRIACAO_CANAL_COMPLETO.md` **excluído** (não arquivado) e substituído por
`marketing/producao/GUIA_CRIACAO_CANAL.md` v2.0, que abre com "o que o canal é" (calculadora,
regra inviolável 1, descarga oficial transcrita de `veredito-front/src/lib/produto/definicaoOficial.ts`)
antes de qualquer configuração de conta. Justificativa de exclusão, não de arquivamento: o v1 não é
história a consultar — é instrução que ainda seria lida como instrução, e é exatamente o mecanismo
pelo qual decisão aposentada volta ("cartela aposentada volta por doc antigo", licao de 12/12).
O `producao/README.md` passa a apontar o alvo novo e registra a exclusão.

**Também registrado:** pacote de publicação do primeiro vídeo criado como artefato por vídeo —
`marketing/VIDEOS/IND-F3-01-ROE/PUBLICACAO.md` (export 1080×1920, timestamps conferidos contra o
corte final de 1:48, tags, gates e o que medir em 24 h). O roteiro fecha, o vídeo é editado, e o
que faltava era o documento do "publicar".

**Correção de 20/12/2026 (noite):** o projeto canônico do corte é `IND-F3-01-ROE/tratamento/IND-F3-01-ROE.mlt`
(montagem refeita por completo; export `bruto/IND-F3-01-ROE.mp4` saiu dele — save 00:21, export 00:26).
A pasta `IND-F3-01-ROE-projeto-montado/` (com `Reparado.mlt`, `legendas.srt` de 42 cues) é versão
intermediária abandonada — **excluída em 20/12/2026** (decisão: apagar; nunca foi versionada; o que
restava de válido — frases fora do corte, música e final — está em `IND-F3-01-ROE/LEIA-ME.md` e
`musica/dawn of change.md`); as legendas que vão ao ar são as cues embutidas no mlt de `tratamento/`
(50 cues, fim 1:42,560), já queimadas e em faixa `mov_text` no export.

**Divergência doc × prática, registrada e não resolvida (20/12/2026):** `GUIA_EDICAO.md` descreve a
montagem em **CapCut** e a estrutura `GRAVACOES_BRUTAS/ · AUDIO_LIMPO/ · EDICAO/ · PUBLICACAO/`; a
montagem real do IND-F3-01-ROE foi em **Shotcut** (`.mlt`, pastas `bruto/ · data/ · overlays/ ·
tratamento/` — a intermediária `IND-F3-01-ROE-projeto-montado/` foi excluída em 20/12/2026 —, com
legendas queimadas na saída e palco por filtro de opacidade — ver o `LEIA-ME.md` de
`IND-F3-01-ROE/`). Não se corrige o guia de edição no mesmo movimento
que se exclui um guia obsoleto: é decisão própria, com custo (o guia tem o passo a passo do CapCut
em §4). Pendência para decidir com o Ivan: ou o fluxo da série passa a ser Shotcut e o guia é
reescrito, ou o CapCut continua o padrão e a montagem da série volta a ele.

---

## D38 — O guia do canal passa a declarar propósito (funil de assinaturas), princípio (sem jargão) e passo a passo com arte

**Sessão de 20/12/2026.** O `GUIA_CRIACAO_CANAL.md` v2.0 definia identidade, sessões e abertura,
mas três verdades do canal não estavam escritas nele: (a) o propósito — o canal é **funil de
aquisição de assinaturas** do Veredito Invest, com educar primeiro e ser **sincero quando a
pessoa não está pronta para investir**; (b) "um vídeo por indicador" valendo para **as duas
séries de hoje** (fundamentalistas e técnicas), que o guia listava em §3 mas não declarava no
texto da descrição do canal; (c) "sem jargão técnico" como **princípio** da identidade, não
apenas como frase da descrição. O passo a passo de abertura (antigo §4, 9 passos sem arte) não
cobre os prompts de geração da arte nem os layouts de família.

**Decisão:** `GUIA_CRIACAO_CANAL.md` v2.1 adiciona:

| Seção | Conteúdo |
|---|---|
| §1.1 | Propósito: funil de assinaturas — educar primeiro; sinceridade com quem não está pronto (exemplo canônico: M7/M8, que o app não mede e o vídeo diz em vez de prometer); a conversão é produto (link com UTM), nunca canal |
| §1.2 | Sem jargão técnico como princípio: fórmula na tela / tradução na fala, termo do nome definido em uma linha, vocabulário do mecanismo do produto veta (§6.1 da série); a identidade do canal obedece o mesmo |
| §2.2 | Nota: "um vídeo por indicador" vale para as duas séries de hoje (fundamentalistas §3.1, técnicas §3.2) e se estende a cada série nova sem reescrever a descrição |
| §3 | Nota das duas séries + terceira sessão só depois das duas em produção |
| §4.1 | **Nova**: arte do canal antes da conta — prompts inline (§2.3 logo, §2.4 banner), prompt base NightCafe repetido para os layouts de thumbnail de família (um por família, nome do indicador na edição, não no prompt), checklist da arte |
| §4.2–§4.5 | Passos renumerados e abertos: conta (com verificação para capa de Short), sessões, publicação (ROE), 24 h e o gatilho das sub-playlists por família |

**O que não muda:** o conteúdo de cada vídeo continua em `estrategia/` e `VIDEOS/` (regra de
precedência do guia, intacta); o passo a passo de publicação do ROE continua apontando para
`VIDEOS/IND-F3-01-ROE/PUBLICACAO.md`; a regra de "uma sessão em produção" de D37 continua
valendo — §4.3 apenas a torna um checklist numerado. M7/M8 seguem sem vídeo (decisão da
`SERIE_INDICADORES.md` §5, não desta decisão).

**Referência:** `GUIA_CRIACAO_CANAL.md` v2.1; precedentes: D37 (sessão como unidade do
canal), D36 (2 min), D35 (mecanismo do produto fora da fala), `FUNIL_CONTEUDO.md`
(estágio 3, link com UTM), `SEO_E_METADADOS.md` §5 (thumbnail), `PROMPT_BASE_NIGHTCAFE.md`
(prompt base das artes).
