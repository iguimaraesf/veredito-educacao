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
| **P16** | **Percentual de participação do sócio CNPI** | Contrato social, apresentação | 🔴 **Aberta — D22** |
| **P17** | Os R$ 2.000/mês do credenciamento são custo total ou incremento sobre os R$ 832? | §9 do Business Model Canvas | 🔴 **Aberta — D22** |
| **P18** | Quem é o analista substituto exigido pelo art. 11? | Credenciamento | 🔴 **Aberta — D22** |
| **P19** | Segregação física de instalações (art. 16, IV) numa operação domiciliar | Viabilidade e custo | 🔴 **Aberta — D22** |
| P11 | Onde o curso vive? | Desenho da trilha B | 🟡 **YouTube** definido. Falta só decidir se a playlist é pública ou restrita |
| ~~P12~~ | ~~Onde os PDFs ficam hospedados?~~ | — | ✅ **Fechada** — não há PDF. Ver D18 |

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
