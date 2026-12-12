# Rituais dos Indicadores Fundamentalistas — Guia Sem Economês

Este documento traduz para a linguagem do dia a dia cada um dos **66 indicadores
fundamentalistas** disponíveis no Veredito Invest, organizados pelo objetivo do
investidor — a pergunta que você está tentando responder — e não pelo nome técnico.

Cada verbete traz o plano em que o indicador aparece, a família que o app usa para
agrupá-lo e a tradução do sinal, com analogia da vida real e a pegadinha que faz
gente experiente errar.

> **Fonte da verdade (reconfirmado em 2026-12-10, guia × código, linha por linha):** o plano mínimo
> de cada indicador vem de
> `veredito-api/src/veredito/adapters/inbound/api/auth/plano.py`; o nome exibido na
> tela e a família vêm de `veredito-front/src/lib/analise/nomesIndicadores.ts`. Os 66 verbetes
> batem com o código em nome, família e tier, com **uma exceção** (o CAGR de 3 anos, abaixo).
> Se um dos dois mudar, este guia precisa ser reconfirado - ele é espelho do app, não opinião.
>
> **Uso:** este é o material de gravação da **Série dos Indicadores** (um vídeo por indicador).
> O ritual de 9 blocos, as ondas e a nomenclatura estão em
> `../../estrategia/SERIE_INDICADORES.md`; o status dos 66 vídeos está em
> `../../VIDEOS/BACKLOG_INDICADORES.md`. Os blocos do verbete alimentam o vídeo assim:
> **O que é** → bloco 4 · **Na vida real** → bloco 5 (com o banco de
> `BANCO_EXEMPLOS_MICRONEGOCIOS.md`) · **Pegadinha** → bloco 7 · **Plano/Família** → bloco 3.

---

## Regra de ouro da linguagem

Nunca usamos "compra" ou "venda". Usamos **favorável** e **desfavorável**.

**Favorável** significa uma coisa só: *o modelo matemático deste indicador aponta a
seu favor, comparado com os outros ativos do mesmo grupo*. Não significa "compre".
**Desfavorável** significa que esse modelo aponta contra — não que o ativo é ruim.

O app é informacional. A decisão é sempre sua, e ela é sua inclusive quando todos os
indicadores concordam.

---

## Quem dá o sinal é você

O Veredito **não recomenda ativo nenhum**. O que ele faz é executar o modelo
matemático de cada indicador que **você escolheu** acompanhar.

Isso muda tudo na leitura:

- Você seleciona quais indicadores importam para você. O app calcula a direção e a
  convicção de cada um deles.
- A pontuação que ordena a lista de ativos é **a sua seleção**, ponderada. Não existe
  "o ranking do Veredito" — existe o ranking dos ativos segundo os indicadores que
  você decidiu valorizar.
- O mesmo ativo sobe ou desce na lista quando você muda a seleção. Uma empresa que
  aparece no topo para quem olha dividendos aparece no meio para quem olha valuation.

Escolher indicadores é, portanto, a decisão mais importante que você toma no app —
antes de olhar qualquer ativo.

---

## O que o app mostra: valor, direção, convicção

Para cada indicador, em cada ativo, o app devolve três números. Entender os três é o
que evita a maioria das leituras erradas.

| Campo | O que é | Faixa |
|---|---|---|
| **Valor do indicador** | O número em si: o ROE, o P/L, a dívida/EBITDA. | O valor real, na unidade do indicador (percentual, múltiplo, reais). |
| **Direção** | Como o modelo lê esse valor: contra ou a favor. | −1 (contra) → 0 (neutro) → +1 (a favor) |
| **Convicção** | Quão sólida é a evidência por trás daquela direção. | 0 (quase nada de dado) → 1 (série completa) |

### Três palavras de balanço que aparecem o guia inteiro

- **EBITDA** — o resultado da atividade antes de quatro coisas: juro (de quem emprestou
  dinheiro), imposto (de quem cobra), depreciação (do desgaste de máquina, prédio,
  equipamento) e amortização (do consumo de ativos intangíveis). É o caixa que a
  operação gera antes desses quatro recortes, e por isso serve de régua para medir
  dívida: "quantos anos deste resultado quitariam o que ela deve".
- **Patrimônio líquido** — o que pertence aos donos: o dinheiro que eles colocaram, mais
  o lucro acumulado que ficou na empresa. É o contrapeso da dívida em vários indicadores.
- **Caixa** — dinheiro disponível agora, não lucro registrado. Uma empresa pode ter lucro
  no papel e caixa apertado porque o cliente ainda não pagou. É por isso que "solvente" e
  "lucrativa" não são a mesma palavra.

### A régua setorial — e por que ela existe

A maioria dos indicadores **não usa um corte numérico fixo**. Ela posiciona o ativo
entre os pares do mesmo grupo. O grupo é procurado do mais parecido para o mais amplo,
até haver gente suficiente para comparar:

```
mesma bolsa + mesmo tipo + mesma indústria   →  se houver pares bastantes
senão, mesma bolsa + mesmo tipo + mesmo setor
senão, mesma bolsa + mesmo tipo
```

Indústria é mais estreito que setor: "cervejarias" é um grupo; "bebidas" é o setor que
as contém. E quando não há pares suficientes em nenhum desses níveis, o indicador ainda
devolve o valor, com direção neutra e convicção baixa — ele não inventa comparação.

```
P10 do grupo  →  direção −1
mediana       →  direção  0
P90 do grupo  →  direção +1
```

Isso não é frescura técnica: é a única forma honesta de comparar. Um ROE de 12% é
excelente numa utility e apenas razoável num banco. Um giro do ativo de 0,3 é normal
em energia e um desastre no varejo alimentar. Margem bruta de 25% é boa no varejo e
péssima em software.

**Consequência prática:** quase nenhum indicador deste guia tem "número mágico". O que
existe é **posição entre pares**. Se você quer um número absoluto, está comparando o
ativo consigo mesmo no tempo — o app também faz isso, pela convicção.

Exceções: alguns indicadores usam escala própria, porque a grandeza já é comparável
em qualquer setor (o Payout Ratio tem alvo em torno do lucro distribuído; o Altman
Z-Score tem zonas publicadas pelo próprio modelo; as Notas Compostas usam nota 0-100).
Onde for o caso, o verbete diz.

### Convicção mede evidência, não qualidade

Convicção alta não significa "empresa boa". Significa "há dados suficientes e
consistentes para essa direção significar algo". Um ROA apurado sobre uma série
contínua de balanços tem convicção alta; o mesmo número vindo de um único trimestre
tem convicção baixa.

E convicção baixa **não é nota ruim**: é aviso de que aquele indicador sabe pouco
sobre aquele ativo.

### "Sem dado" não é zero

Quando falta o dado de origem, o indicador **se abstém** — ele simplesmente não
aparece. Na tabela, isso aparece como "sem dado", não como pontuação baixa. Dois
estados diferentes, que exigem leituras diferentes:

- **Sem dado** = o app não tem informação sobre esse ativo nesse indicador. Pode ser
  ETF, BDR sem balanço, ativo novo, ou dado que o fornecedor não publica.
- **Direção negativa** = o app tem o dado e ele aponta contra.

Um indicador se abstém de propósito quando o número não teria leitura honesta. Ex.:
o P/L de uma empresa em prejuízo. P/L de −3 e P/L de −300 descrevem situações
opostas, e gravar qualquer um dos dois criaria um "barato" falso no ranking.

---

## Fundamentalista forma a carteira; técnico trata do momento

Os dois tipos de indicador respondem perguntas diferentes, em momentos diferentes.
Misturá-los é a fonte mais comum de decisão confusa.

| | Fundamentalistas | Técnicos |
|---|---|---|
| Pergunta | **Este ativo merece estar na minha carteira?** | **Este é o momento de entrar ou sair do que já escolhi?** |
| Olha para | O negócio: balanço, resultado, fluxo de caixa, dividendos, preço cobrado pela empresa. | O preço no tempo: tendência, força, volume, oscilação. |
| Horizonte | Meses e anos. O dado é contábil — atualiza com a divulgação do resultado. | Dias e semanas. |
| Serve para | Montar e revisar a lista de ativos que você acompanha; saber por que cada um está lá. | Decidir quando agir sobre uma escolha já feita. |

A ordem prática é essa: **primeiro o fundamentalista decide o quê; depois o técnico
discute quando.** Um indicador técnico favorável sobre um ativo que você não
escolheria pelo fundamentalista não muda a resposta do *se* — o técnico só
discute o *quando*, e só depois de a estratégia já ter decidido *o quê*.

---

## Como ordenar a Lista de Ativos

A tela do app que mostra os ativos lado a lado é a **Lista de Ativos** (os economistas
chamam isso de *screener*). É onde os indicadores viram comparação.

**A ordem inicial é por pontuação** — a coluna **"Consenso Fund."**. Essa pontuação é
a média ponderada das direções dos indicadores **que você selecionou**, com as famílias
pesando diferente:

| Família | Peso na pontuação |
|---|---|
| Rentabilidade, Valuation, FII — Portfólio | Máximo |
| Endividamento e Solvência | Alto |
| Dividendos | Médio |
| Liquidez e Negociação | Baixo — serve para desempatar, não para vencer |
| Caixa e Investimento, Tributos e Retenção | Baixo |
| Notas Compostas | Zero (elas já agregam as outras famílias; contariam o mesmo sinal duas vezes) |

O peso baixo de Liquidez é deliberado e já foi medido: ranquear com peso alto em
liquidez colocou BDRs, câmbio e FIIs de volume alto no topo da lista, na frente de
negócios melhores.

Na coluna do consenso aparecem ainda duas sub-medidas:

| Coluna | O que mostra |
|---|---|
| **Conv.** | Convicção média dos indicadores selecionados para aquele ativo. |
| **Convrg.** | Convergência — quanto os indicadores selecionados concordam entre si. |

**Toda coluna da tabela é clicável para reordenar:** preço, setor, indústria,
consenso técnico, convicção, e o valor de qualquer indicador. A ordem por pontuação é
o ponto de partida, não a ordem "certa". Se a sua pergunta é "quais têm o menor
Preço sobre Valor Patrimonial", ordene por essa coluna e leia com a convicção ao lado.

Duas coisas para não esquecer ao reordenar:

1. **"Sem dado" agrupa junto.** Quem ordena por um indicador vê um bloco de ativos sem
   aquele dado. Isso é ausência de informação, não pontuação baixa — não interprete
   como "os piores".
2. **Mudar a seleção de indicadores muda a ordem da lista.** Duas pessoas abrindo a
   mesma tela veem rankings diferentes, e ambas estão certas. A lista ordena ativos
   segundo o que *você* decidiu valorizar.

---

## SUMÁRIO — nove objetivos

| # | A pergunta que você está fazendo | Família no app | Indicadores |
|---|---|---|---|
| [1](#1-esse-ativo-pode-me-dar-prejuízo-grave) | Esse ativo pode me dar prejuízo grave? | Endividamento e Solvência | 8 |
| [2](#2-consigo-entrar-e-sair-quando-quiser) | Consigo entrar e sair quando quiser? | Liquidez e Negociação | 7 |
| [3](#3-é-um-negócio-bom-gera-lucro-de-verdade) | É um negócio bom: gera lucro de verdade? | Rentabilidade | 17 |
| [4](#4-vai-me-pagar-dinheiro-recorrente) | Vai me pagar dinheiro recorrente? | Dividendos | 9 |
| [5](#5-o-preço-cobrado-é-justo) | O preço cobrado é justo? | Valuation | 10 |
| [6](#6-quanto-do-lucro-vai-para-o-futuro-do-negócio) | Quanto do lucro vai para o futuro do negócio? | Caixa e Investimento | 3 |
| [7](#7-quanto-do-lucro-fica-com-o-governo) | Quanto do lucro fica com o governo? | Tributos e Retenção | 3 |
| [8](#8-fii-o-que-o-fundo-tem-dentro) | FII: o que o fundo tem dentro? | FII — Portfólio | 4 |
| [9](#9-notas-que-já-juntam-vários-indicadores) | Já existe uma nota que junta vários indicadores? | Notas Compostas | 5 |

**Sobre as famílias do app.** Elas são exatamente as que a tela mostra — o guia não
inventou agrupamento próprio. Três coisas que você esbarra nelas:

- **FII — Portfólio só existe para fundo imobiliário.** Os quatro indicadores dessa
  família se abstém para ação, BDR e ETF: não aparecem, porque não há portfólio
  imobiliário por trás de uma ação.
- **Não existe família "Crescimento" no app.** Os indicadores de crescimento pertencem
  a Rentabilidade, porque são a prova de que a rentabilidade se mantém.
- **As Notas Compostas vêm por último de propósito.** Elas só fazem sentido depois de
  entender o que juntam.

---

## 1. Esse ativo pode me dar prejuízo grave?

**Família: Endividamento e Solvência · 8 indicadores**

A pergunta desta família é a mais básica de todas: a empresa consegue pagar o que
deve? Ela vem antes de qualquer análise de preço, porque uma ação "barata" com
endividamento excessivo costuma estar barata justamente porque o mercado está
precificando risco de calote — não pechincha.

**Os nomes da família, em português simples.** *Solvência* é a condição de quem
consegue honrar o que deve: as contas chegam e o dinheiro existe. *Insolvência* é o
contrário — a empresa tem a obrigação, mas não tem como pagar na data. Não é "prejuízo"
(vender por menos do que custou); é **falta de dinheiro para cumprir o vencimento**, e é
o caminho que leva a uma recuperação judicial, a um alongamento forçado de dívida ou ao
fim. Por isso esta família mede três coisas separadas: quanto ela deve
(Dívida sobre Patrimônio, Dívida sobre EBITDA, Dívida Líquida sobre EBITDA), se a
operação paga o custo dessa dívida (Cobertura de Juros), se ela tem dinheiro para o mês
que vem (Liquidez Corrente, Liquidez Seca) e, no fim, um exame que junta tudo
(Altman Z-Score). Uma empresa lucrativa pode ficar insolvente; uma empresa no vermelho
pode estar solvente porque tem caixa. São perguntas diferentes, e os indicadores daqui
respondem cada uma delas.

### Dívida sobre Patrimônio (Debt-to-Equity)
**Plano:** Básico · **Família:** Endividamento e Solvência · **Bom para:** medir quanta da estrutura do negócio veio de empréstimo e quanta veio dos donos

- **O que é:** Quanto a empresa deve em comparação com o dinheiro que os donos colocaram nela.
- **Na vida real:**
  - **Favorável:** dívida baixa em relação ao patrimônio — a estrutura pertence a quem investiu. A padaria do bairro que comprou o forno à vista e deve só a conta de luz do mês.
  - **Neutro:** alavancagem moderada, nem folga nem aperto. O apartamento comprado com 30% de entrada e o resto financiado: endividado, mas dependente do banco apenas no ritmo previsto.
  - **Desfavorável:** dívida várias vezes maior que o patrimônio. A frota de táxi comprada quase inteira com empréstimo, em que o dono entrou com muito pouco do próprio bolso e depende do banco para continuar rodando.
- **Pegadinha:** Este indicador **não compara setores** — bancos e fundos imobiliários operam estruturalmente mais alavancados que indústrias. Compare a empresa com ela mesma ao longo do tempo, não com a empresa de outro setor.

### Cobertura de Juros
**Plano:** Básico · **Família:** Endividamento e Solvência · **Bom para:** saber se a operação sozinha paga o custo da dívida

- **O que é:** Quantas vezes o lucro da atividade principal cobre a conta de juros do período — sem precisar de empréstimo novo, venda de ativo ou emissão de ações.
- **Na vida real:**
  - **Favorável:** folga ampla — os juros são despesa irrelevante diante do que a operação gera. A clínica odontológica cujo resultado do mês cobre dez vezes o juro do equipamento financiado.
  - **Neutro:** cobertura modesta, sem folga. A loja de roupas do shopping que cobre os juros do capital de giro com uma sobra pequena.
  - **Desfavorável:** a operação não paga nem os juros, e a empresa precisa se refinanciar para honrar o que já deve. O restaurante cuja despesa da cozinha mal sobra para a parcela do empréstimo feito para reformar o salão.
- **Pegadinha:** O indicador compara lucro **operacional** com juros. Em economia de juros altos, uma empresa que ia bem no trimestre anterior pode entrar na faixa crítica sem que nada da operação tenha mudado.

### Dívida sobre EBITDA
**Plano:** Profissional · **Família:** Endividamento e Solvência · **Bom para:** traduzir dívida em "anos de trabalho" para quitá-la

- **O que é:** Quantos anos da geração de caixa operacional da empresa seriam necessários para quitar toda a dívida, mantendo tudo mais igual.
- **Na vida real:**
  - **Favorável:** dívida que poucos anos de caixa quitam com folga. O produtor rural que liquidaria o financiamento do trator com duas safras de milho.
  - **Neutro:** dívida relevante, mas pagável no prazo combinado, sem precisar refinanciar. A gráfica que carrega o empréstimo das impressoras e quita como combinado com o banco.
  - **Desfavorável:** alavancagem pesada; qualquer crise de juros ou de receita sufoca o caixa. A empresa de eventos que precisaria de quase dez anos do que gera para quitar o empréstimo contraído no pico da crise.
- **Pegadinha:** É o número que analistas de crédito mais olham, mais que dívida/patrimônio. E é justamente por isso que ele **abstém** quando o EBITDA é zero ou negativo: empresa que queima caixa operacionalmente tem um problema mais grave que alavancagem, e a razão perderia o sentido.

### Dívida Líquida sobre EBITDA
**Plano:** Profissional · **Família:** Endividamento e Solvência · **Bom para:** ver a dívida real, descontando o caixa que a empresa já tem

- **O que é:** A mesma medida acima, mas descontando do total devido o dinheiro que a empresa já tem parado no balanço. É o número que credor e comitê de investimento realmente olham.
- **Na vida real:**
  - **Favorável:** dívida líquida baixa, ou até negativa. O condomínio que tem mais dinheiro em conta do que empréstimos pendentes: nada deve de fato.
  - **Neutro:** dívida descontada do caixa que se paga em alguns anos. O proprietário que deve R$ 120 mil mas tem R$ 90 mil na poupança: sobram R$ 30 mil de dívida real.
  - **Desfavorável:** dívida líquida alta, o nível em que contratos de empréstimo começam a ser rompidos no mercado brasileiro. O importador cuja dívida, mesmo descontado o caixa, leva anos de faturamento.
- **Pegadinha:** Os dois indicadores de dívida **coexistem porque a diferença entre eles é a informação**: dívida bruta alta com líquida baixa é perfil de empresa defensiva, que capta dinheiro antecipadamente e guarda. As duas altas juntas é alavancagem de verdade.

### Liquidez Corrente
**Plano:** Profissional · **Família:** Endividamento e Solvência · **Bom para:** saber se a empresa paga as contas dos próximos meses

- **O que é:** Compara tudo o que vira dinheiro em curto prazo (caixa, recebíveis, estoque) com as contas que vencem no curto prazo.
- **Na vida real:**
  - **Favorável:** tudo o que vira dinheiro em curto prazo cobre as contas do mês com folga. O consultório que tem em conta e a receber mais que o dobro das faturas que vencem nos próximos trinta dias.
  - **Neutro:** o que entra paga o que vence, sem sobra. A papelaria que cobre o aluguel, o fornecedor e as contas do mês exatamente na linha.
  - **Desfavorável:** as contas vencem antes de a empresa ter dinheiro para pagá-las. A oficina que precisa renegociar o fornecedor porque o caixa do mês não alcança o que vence.
- **Pegadinha:** O número usa **régua setorial** — o que é folga numa indústria é aperto na outra. E ele inclui estoque, que não paga boleto de fornecedor se estiver encalhado. Por isso existe a Liquidez Seca.

### Liquidez Seca
**Plano:** Profissional · **Família:** Endividamento e Solvência · **Bom para:** a versão desconfiada da liquidez — sem estoque na conta

- **O que é:** A mesma comparação da liquidez corrente, mas tirando o estoque do lado dos recursos. Só entra no cálculo o que é dinheiro ou está perto disso.
- **Na vida real:**
  - **Favorável:** honra os compromissos de curto prazo sem depender de vender estoque. A distribuidora de bebidas que tem em conta e a receber o suficiente para pagar o fornecedor do mês, com o depósito cheio ou vazio.
  - **Neutro:** paga o que vence sem folga e sem aperto. A loja de materiais de construção que cobre as contas do mês com o dinheiro que entra, sem sobra para antecipar nada.
  - **Desfavorável:** a folga existe só porque existe estoque, e estoque pode demorar a virar dinheiro. O lojista que tem R$ 200 mil em estoque de casacos de inverno em julho: o estoque é valor, mas não paga o fornecedor em agosto.
- **Pegadinha:** Compara com a Liquidez Corrente do mesmo ativo. Os dois bons = folga real. Corrente boa e seca ruim = folga de estoque.

### Altman Z-Score
**Plano:** Profissional · **Família:** Endividamento e Solvência · **Bom para:** um exame consolidado do risco de insolvência — a empresa não ter como pagar o que deve na data

- **O que é:** Uma fórmula clássica de 1968 (Edward Altman) que combina cinco índices do balanço numa nota só, para estimar risco de problemas financeiros graves em até dois anos. Bancos e agências de rating usam variantes dela até hoje.
- **Na vida real:**
  - **Favorável:** nota na zona segura do modelo — balanço com margem para absorver um choque. A fábrica de embalagens com caixa próprio, poucas dívidas vencendo e margem estável: o exame não aponta risco.
  - **Neutro:** nota na zona intermediária, que o modelo original chama literalmente de zona cinzenta: risco incerto. A transportadora que paga em dia mas depende de financiamento para renovar a frota — o exame não conclui nem absolve nem condena.
  - **Desfavorável:** nota na zona de perigo do modelo. A construtora com prejuízo acumulado, dívidas vencendo e patrimônio consumido: o exame cruza tudo isso e apita.
- **Pegadinha:** Duas. Primeiro: o modelo funciona bem para empresas industriais tradicionais e perde precisão em bancos e seguradoras. Segundo: aqui, o cálculo usa patrimônio líquido total como aproximação de "lucros retidos", o que tende a deixar a nota **levemente otimista para empresas que abriram capital recentemente**. Trate a zona cinzenta com cautela extra nesses casos.

### Dependência de Capital de Terceiros
**Plano:** Completo · **Família:** Endividamento e Solvência · **Bom para:** ver quanto do valor que a empresa cria vai para pagar quem emprestou dinheiro, espaço ou equipamento

- **O que é:** Fração do valor adicionado pela empresa que é destinada a remunerar capital de terceiros: juros, aluguéis pagos, financiamentos.
- **Na vida real:**
  - **Favorável:** fatia pequena comparada com os pares — o valor que a empresa cria fica com ela. A gráfica própria que é dona das máquinas e do galpão: quase nada do que produz vaza para juros e aluguéis.
  - **Neutro:** dependência comum ao grupo. O consultório que paga aluguel da sala e financia um equipamento, como os consultórios ao redor.
  - **Desfavorável:** fatia grande — boa parte do que a empresa produz serve para pagar quem emprestou dinheiro, espaço ou equipamento. A transportadora cuja receita mal sobra depois de leasing dos caminhões, aluguel do pátio e juros do capital de giro.
- **Pegadinha:** Só existe para **ação** — o indicador se abstém para FII, BDR, ETF, cripto e câmbio, porque depende da demonstração de Valor Adicionado. E ele compara com os pares do setor: o que é dependência alta no varejo pode ser rotina em infraestrutura.

---

## 2. Consigo entrar e sair quando quiser?

**Família: Liquidez e Negociação · 7 indicadores**

Esta família não fala da qualidade do negócio. Fala de **execução**: o risco de você
escolher certo e não conseguir converter a escolha em dinheiro. Por isso ela tem o
peso mais baixo na pontuação da Lista de Ativos — serve para desempatar dois ativos
equivalentes, não para colocar um ativo melhor para trás.

### Liquidez
**Plano:** Básico · **Família:** Liquidez e Negociação · **Bom para:** saber quanto dinheiro o ativo movimenta por dia

- **O que é:** O valor em reais que o ativo movimenta por pregão, na média das últimas negociações com negócio, posicionado contra os pares do mesmo grupo.
- **Na vida real:**
  - **Favorável:** movimentação acima da mediana dos pares — entrar e sair sem mexer no preço. A ação que muda de dono bilhões de vezes por dia, como o carro popular usado que encontra comprador em uma semana.
  - **Neutro:** na faixa típica do grupo. O fundo imobiliário mediano negocia o suficiente para uma ordem pequena sair no mesmo dia sem pressionar o preço.
  - **Desfavorável:** abaixo dos pares: o risco é ficar preso sem conseguir vender na hora que quiser. O ativo de nicho que passa pregões inteiros sem negócio, como a casa de alto padrão anunciada há um ano sem proposta.
- **Pegadinha:** Liquidez é medida em **reais**, não em quantidade de cotas. Um fundo de cota cara negociando 50 mil cotas por dia é muito mais líquido que um de cota barata negociando 100 mil. Foi esse efeito que já empurrou ativos ilíquidos para o topo de rankings. E liquidez é propriedade do **presente**: um ativo que secou há um ano não é líquido só porque foi movimentado nos últimos cinco.

### Giro de Negociação
**Plano:** Básico · **Família:** Liquidez e Negociação · **Bom para:** medir a liquidez em relação ao tamanho do próprio ativo

- **O que é:** Quanto do capital que está de fato em circulação nesse ativo muda de dono por dia. É liquidez relativa, não absoluta.
- **Na vida real:**
  - **Favorável:** parte relevante do que está em circulação está disponível para você comprar ou vender. O condomínio de 100 apartamentos em que 30 trocam de dono por mês: sempre há porta aberta.
  - **Neutro:** giro típico do tipo de ativo. O fundo imobiliário mediano negocia uma fração das cotas todo dia — suficiente, sem sobra.
  - **Desfavorável:** giro mínimo: quase ninguém negocia aquele ativo, e o preço que você vê na tela não é o preço que você consegue. O prédio de 500 apartamentos em que uma unidade muda de dono por ano.
- **Pegadinha:** Um ativo pequeno pode ter "Liquidez" favorável e giro ruim ao mesmo tempo — o primeiro mede volume absoluto, este mede volume contra o tamanho do próprio ativo. Foi exatamente um fundo imobiliário de fundamentos sólidos e volume diário baixo que motivou criar este indicador.

### Beta (Risco Sistemático)
**Plano:** Básico · **Família:** Liquidez e Negociação · **Bom para:** saber quanto o ativo balança junto com a bolsa inteira

- **O que é:** A sensibilidade do movimento do ativo em relação ao mercado (Ibovespa, para ações, FIIs e BDRs na BVMF). Beta 1 acompanha o mercado; abaixo de 1 se move menos; acima de 1 amplifica.
- **Na vida real:**
  - **Favorável:** oscila menos que o conjunto. O caminhão pesado que anda firme em estrada com vento: uma utility que mal se move quando a bolsa cai.
  - **Neutro:** acompanha o conjunto. Um fundo de índice que sobe e desce na cadência do mercado — nem amplifica nem amortece.
  - **Desfavorável:** amplifica a queda. O carro esportivo que balança com qualquer vento: a empresa de tecnologia pequena que despenca o dobro da bolsa nos dias ruins.
- **Pegadinha:** Duas, e as duas importam. Beta mede **oscilação de preço**, não risco de falência da empresa. E a direção aqui reflete uma escolha de filosofia do app, não uma lei: quem busca ganho maior aceitando volatilidade deve ler "desfavorável" como *mais arriscado*, não como *errado*. Beta próximo de 1 é sinal ambíguo — o app dá convicção baixa nesse caso.

### Amplitude Anual
**Plano:** Profissional · **Família:** Liquidez e Negociação · **Bom para:** ver quanto o preço oscilou nos últimos doze meses

- **O que é:** A distância entre a máxima e a mínima do último ano, medida como proporção do piso: `(máxima − mínima) ÷ mínima`.
- **Na vida real:**
  - **Favorável:** preço estável para os pares do grupo. O aluguel de um imóvel residencial que variou entre R$ 300 mil e R$ 330 mil ao longo do ano.
  - **Neutro:** oscilação comum ao segmento. O terreno urbano que subiu e desceu dentro da faixa que os terrenos vizinhos também percorreram.
  - **Desfavorável:** o preço não sabe para onde vai. O mesmo imóvel anunciado entre R$ 300 mil e R$ 600 mil no ano é um mercado indeciso — como uma ação de commodity no pico do ciclo.
- **Pegadinha:** A leitura é **invertida** — menos oscilação é melhor. E a comparação é setorial por construção: utility oscila pouco, varejo e mineração oscilam muito; comparar amplitude de uma utility com a de uma mineradora pelo número absoluto não significa nada.

### Liberdade de Negociação
**Plano:** Completo · **Família:** Liquidez e Negociação · **Bom para:** medir a liquidez realmente disponível no mercado para este ativo

- **O que é:** Combina três coisas: quanto das ações está de fato em livre circulação, o preço implícito de cada uma e o valor financeiro total daquilo que circula.
- **Na vida real:**
  - **Favorável:** boa parcela do valor está em livre circulação — há oferta para executar sua ordem. A empresa familiar que vendeu 40% das ações na abertura de capital e mantém isso girando no mercado.
  - **Neutro:** parte moderada circulando. O fundo cujo controlador guarda a maior parte das cotas, mas deixa uma faixa razoável negociando todo dia.
  - **Desfavorável:** pouco valor em circulação: risco de execução, com preço de tela que não reflete o que você consegue negociar. A empresa em que 90% das ações pertencem a um único controlador tem capitalização enorme, mas sobra pouca coisa à venda.
- **Pegadinha:** Percentual baixo de ações livres reduz a direção mesmo que o valor em circulação pareça razoável. E o indicador se abstém quando faltar qualquer um dos três dados — não existe meio cálculo aqui.

### Volume Financeiro
**Plano:** Completo · **Família:** Liquidez e Negociação · **Bom para:** comparar o volume do dia com o volume típico do setor

- **O que é:** O volume negociado no último pregão, comparado com a **mediana** do grupo de pares (a indústria; se não houver pares suficientes, o setor).
- **Na vida real:**
  - **Favorável:** acima da mediana dos pares. Seu restaurante recebeu 80 clientes hoje enquanto restaurantes parecidos com o seu recebem 40.
  - **Neutro:** na faixa típica do segmento. A padaria da esquina recebendo o mesmo movimento das padarias do bairro.
  - **Desfavorável:** muito abaixo da mediana: pode ser cilada de spread alto e dificuldade de entrada e saída, mesmo com outros indicadores favoráveis. A loja que abre e fecha o dia com três clientes.
- **Pegadinha:** Usa mediana e não média, de propósito: um nome gigante do grupo não deve puxar a régua para cima e fazer todos os outros parecerem ilíquidos.

### Movimentação Financeira
**Plano:** Completo · **Família:** Liquidez e Negociação · **Bom para:** medir o giro financeiro em reais frente aos pares diretos

- **O que é:** Preço × volume negociado no dia, comparado com a mediana do grupo setorial do ativo.
- **Na vida real:** Não é quantos clientes entraram na loja; é quantos reais saíram pela caixa hoje.
  - **Favorável:** reais movimentando bem acima dos pares — a cafeteria cheia que fecha o dia com um caixa alto para o tamanho do bairro.
  - **Neutro:** caixa típico do grupo. A banca de jornal que gira o esperado para uma banca do seu porte.
  - **Desfavorável:** abaixo da mediana: negocia pouco para o grupo, o que pesa para quem opera valores maiores — a loja de esquina que abre o dia inteiro e fatura quase nada.
- **Pegadinha:** Diferente de Volume Financeiro (volume isolado) e de Giro de Negociação (giro sobre o valor de mercado). Os três medem liquidez de ângulos diferentes; ver os três discordando é normal e informativo.

---

## 3. É um negócio bom: gera lucro de verdade?

**Família: Rentabilidade · 17 indicadores**

A família mais populosa do catálogo, e a que pesa mais junto com Valuation. Ela não
mede uma coisa só: mede **quanto** o negócio devolve, **de onde** vem essa devolução,
**com que qualidade** e **se ela se repete**. Por isso os indicadores de crescimento
moram aqui — crescimento é a prova de que a rentabilidade não foi sorte de um ano.

### Retorno sobre Patrimônio Líquido (ROE)
**Plano:** Básico · **Família:** Rentabilidade · **Bom para:** saber se a gestão faz o dinheiro dos donos render

- **O que é:** Quanto de lucro a empresa gera para cada real que os sócios colocaram de bolso nela.
- **Na vida real:**
  - **Favorável:** o dinheiro dos donos rende acima dos pares. A lanchonete aberta com R$ 100 mil próprios que lucra R$ 25 mil limpos no ano.
  - **Neutro:** rende na faixa típica do segmento. O restaurante do bairro que devolve aos donos o mesmo percentual que os restaurantes concorrentes devolvem.
  - **Desfavorável:** o capital próprio não rende, ou rende abaixo dos pares. O salão de beleza cujo lucro mal cobre a inflação do ano, ou que fecha no vermelho e consome parte do que os sócios colocaram.
- **Pegadinha:** Dívida alta **infla** o ROE artificialmente — o empréstimo não entra no patrimônio, então o denominador encolhe e a proporção dispara. Uma empresa arriscada pode ter ROE excelente. É por isso que ROIC e Dívida sobre Patrimônio existem.

### Retorno sobre Capital Investido (ROIC)
**Plano:** Completo · **Família:** Rentabilidade · **Bom para:** medir eficiência real, sem deixar a dívida maquiar o resultado

- **O que é:** O retorno gerado sobre **todo** o capital que movimenta o negócio: o dos acionistas mais o dos bancos, descontando o caixa parado.
- **Na vida real:**
  - **Favorável:** o capital total do negócio — o seu e o do banco — rende acima do que custa captá-lo. A oficina montada com R$ 40 mil próprios e R$ 60 mil emprestados que gera lucro suficiente sobre os R$ 100 mil e ainda sobra.
  - **Neutro:** rende um pouco acima do custo do dinheiro, sem folga. A transportadora cuja frota financiada paga o financiamento e deixa uma margem estreita.
  - **Desfavorável:** o retorno fica abaixo do custo do capital — a empresa destrói valor ao tentar crescer. A rede de lojas que abriu unidades novas com empréstimo e cada unidade rende menos do que os juros que ela carrega.
- **Pegadinha:** É o indicador mais difícil de enganar, porque soma a dívida de volta ao capital investido. Quando ROE é alto e ROIC é medíocre, a leitura correta não é "empresa rentável" — é "empresa alavancada".

### Margem Operacional
**Plano:** Básico · **Família:** Rentabilidade · **Bom para:** medir a eficiência da atividade principal, antes de juros e impostos

- **O que é:** Quanto sobra de lucro na atividade principal para cada R$ 100 vendidos, antes de pagar juros de dívida e impostos.
- **Na vida real:**
  - **Favorável:** sobra da atividade principal acima dos pares, e em expansão. A marmitaria que vende por R$ 20, gasta R$ 8 com ingredientes e R$ 6 com aluguel e funcionários, e ainda amplia essa sobra ano após ano.
  - **Neutro:** sobra típica do segmento. A pizzaria do bairro que mantém, trimestre após trimestre, a mesma fatia da venda como lucro da operação.
  - **Desfavorável:** a sobra encolhe contra os pares: a concorrência barateou tudo ou os custos subiram além do que a empresa consegue repassar. A mesma marmitaria que chega a gastar R$ 17 dos R$ 20 para entregar o prato.
- **Pegadinha:** Margem alta em commodities (petróleo, minério) costuma ser preço internacional alto, não mérito da gestão.

### Margem Bruta
**Plano:** Básico · **Família:** Rentabilidade · **Bom para:** medir poder de preço — quanto sobra depois de pagar só o custo direto do produto

- **O que é:** O dinheiro que sobra logo depois de pagar o custo direto de fabricar ou comprar o que foi vendido, antes de qualquer despesa administrativa, comercial ou tributária.
- **Na vida real:**
  - **Favorável:** poder de preço sustentado contra os pares. A marca que compra a camiseta por R$ 20 e vende por R$ 100 há anos, sem precisar baixar o preço.
  - **Neutro:** sobra padrão do segmento. A loja que compra por R$ 40 e vende por R$ 80, como as outras lojas da mesma rua.
  - **Desfavorável:** a sobra encolhe contra os pares: produzir está ficando mais caro do que a empresa consegue cobrar. O revendedor que passou a pagar R$ 70 na mesma camiseta e continua vendendo por R$ 80.
- **Pegadinha:** É a margem **mais dependente de setor** do catálogo e a menos manipulável. Nunca compare margem bruta de supermercado com a de uma grife ou de um software. E é a margem onde mexer exige mexer em receita ou custo de produto — coisas que aparecem rápido no estoque e no caixa.

### Margem Líquida
**Plano:** Básico · **Família:** Rentabilidade · **Bom para:** ver o que realmente sobra para o dono depois de tudo

- **O que é:** Quanto sobra para o acionista de cada real vendido depois de custo do produto, despesas operacionais, resultado financeiro, impostos e itens não recorrentes.
- **Na vida real:**
  - **Favorável:** sobra limpa, acima dos pares e estável. O profissional autônomo que, depois de aluguel, mercado, escola, IPVA e cartão, ainda fecha o mês com dinheiro novo na conta.
  - **Neutro:** sobra estreita porém positiva, como a dos vizinhos de atividade. A papelaria que termina o mês com um resto pequeno, mês após mês.
  - **Desfavorável:** fatura muito e deixa quase nada. A transportadora que movimenta milhões e fecha no zero — ou no vermelho, porque os juros do financiamento comeram o resultado.
- **Pegadinha:** É o degrau mais completo e o mais ruidoso da cascata. A venda de um terreno ou um crédito tributário pode inflar a margem de um trimestre de forma que não se repete. E a informação real está na **diferença** entre as três margens: bruta alta com líquida baixa aponta despesa pesada ou dívida cara; as três caindo juntas apontam perda de poder de preço.

### Margem EBITDA
**Plano:** Básico · **Família:** Rentabilidade · **Bom para:** comparar a operação pura entre empresas com dívidas e impostos diferentes

- **O que é:** A eficiência da operação isolada de três coisas que não são operacionais: como a empresa se financia (juros), em que regime tributário opera (impostos) e quanto investiu no passado (depreciação e amortização).
- **Na vida real:**
  - **Favorável:** a operação gera caixa acima dos pares, independentemente de como cada um se financiou. O transportador cuja frota rende bem por caminhão, seja ela comprada à vista ou financiada.
  - **Neutro:** eficiência operacional típica do segmento. A construtora cuja obra entrega, no canteiro, a margem que as construtoras do porte dela entregam.
  - **Desfavorável:** EBITDA positivo com margem líquida vermelha — todo o lucro da operação está sendo engolido por juros. A empresa que opera bem e ainda assim fecha no negativo depois da parcela do empréstimo.
- **Pegadinha:** EBITDA **ignora capex**, e capex é caixa que sai de verdade. Margem EBITDA alta com fluxo de caixa livre cronicamente negativo é o padrão de empresa que "gera caixa" até a conta do imobilizado chegar. Cruzar com FCF Yield e Qualidade do Lucro.

### Retorno sobre Ativo (ROA)
**Plano:** Profissional · **Família:** Rentabilidade · **Bom para:** medir quanto lucro a empresa tira do que ela possui

- **O que é:** O lucro gerado em relação a tudo o que a empresa tem: fábricas, estoques, equipamentos, caixa.
- **Na vida real:**
  - **Favorável:** cada imóvel alugado traz lucro alto comparado ao preço de compra — o pequeno locador que comprou barato e rende bem sobre o que investiu.
  - **Neutro:** retorno típico do segmento. A rede de agências bancárias, que opera com retorno baixo sobre uma base enorme de ativos e isso é normal ali.
  - **Desfavorável:** capital parado produzindo pouco. A indústria que gastou bilhões em galpões e a linha de produção rende uma fração do que os concorrentes tiram das suas.
- **Pegadinha:** Compara com **pares do setor** ou não compara nada. Banco opera com retorno de 1-2% sobre ativos e isso é normal; software passa de 15%. O número absoluto diz pouco.

### Giro do Ativo
**Plano:** Profissional · **Família:** Rentabilidade · **Bom para:** entender COMO a empresa chega ao retorno, não só quanto ela chegou

- **O que é:** Quantos reais de receita a empresa produz para cada real que tem no balanço. É a velocidade do motor do negócio.
- **Na vida real:**
  - **Favorável:** o motor gira rápido. O hortifrúti que repõe estoque toda semana e produz muita receita sobre poucos ativos.
  - **Neutro:** giro típico do ramo. A loja de móveis que vende no ritmo esperado para o porte dela.
  - **Desfavorável:** mercadoria encalhada, fábrica parada, capital parado. A loja de pianos que vende um instrumento por mês e mantém o salão e o estoque intactos o ano inteiro.
- **Pegadinha:** É o indicador **mais dependente de setor do catálogo** — utility opera perto de 0,3, varejo alimentar passa de 2,0. E ele é um dos fatores que explicam o ROE: duas empresas com o mesmo ROE podem ter chegado lá por margem alta e giro baixo (marca premium) ou margem baixa e giro alto (varejo). Giro é operacional e difícil de copiar; alavancagem é financeira e desaparece quando o crédito seca.

### Lucro por Ação
**Plano:** Básico · **Família:** Rentabilidade · **Bom para:** saber quanto do lucro cabe na sua parte

- **O que é:** Quanto do lucro total da empresa corresponde a cada ação — a fração que é sua.
- **Na vida real:** A empresa tem 100 ações no total e lucrou R$ 1.000 no ano: R$ 10 por ação.
  - **Favorável:** a fração que é sua cresce ano após ano — a pequena editora que dobrou o lucro por ação em três anos.
  - **Neutro:** a mesma fração de sempre. A distribuidora local que entrega R$ 10 por ação há quatro anos, sem avanço e sem queda.
  - **Desfavorável:** a fração é negativa — a empresa teve prejuízo e cada ação carrega sua parte, como a gráfica que fechou o ano no vermelho.
- **Pegadinha:** Se a empresa emite muitas ações novas para levantar dinheiro, o lucro total pode subir enquanto o lucro **por ação** cai — diluição. É o caso clássico de "a empresa cresceu e você não".

### Qualidade do Lucro
**Plano:** Profissional · **Família:** Rentabilidade · **Bom para:** checar se o lucro do relatório virou dinheiro no caixa

- **O que é:** Compara o lucro contábil com o caixa que a operação de fato gerou no mesmo período. Lucro é uma opinião (depende de estimativas, provisões, critérios de reconhecimento de receita); caixa é um fato.
- **Na vida real:**
  - **Favorável:** o lucro do papel virou dinheiro no caixa. A loja de bairro que vende à vista: o que aparece como lucro está de fato na conta.
  - **Neutro:** caixa acompanhando o lucro com pequena defasagem, comum em quem vende a prazo. A distribuidora que fatura com 30 dias de prazo e recebe dentro do esperado.
  - **Desfavorável:** lucro bonito no papel e caixa fraco. Você fechou o mês com "lucro" de R$ 10 mil porque vendeu tudo fiado, e os clientes ainda não pagaram — é a divergência que precedeu escândalos contábeis famosos.
- **Pegadinha:** Empresa em expansão acelerada pode ter atraso temporário entre registrar a venda e receber, e isso precisa se normalizar. E há um caso atípico que o app trata separado: prejuízo contábil com caixa positivo, comum em negócio com muita depreciação — sinal levemente positivo, com convicção reduzida.

### Previsibilidade de Lucro
**Plano:** Profissional · **Família:** Rentabilidade · **Bom para:** saber se o lucro é linha reta ou montanha-russa

- **O que é:** Mede quão estável foi o lucro por ação ao longo dos últimos períodos. Quanto menor a variação em relação à média, mais previsível.
- **Na vida real:**
  - **Favorável:** renda que se repete igual todo mês. O servidor público com salário fixo: dá para prever o ano inteiro olhando o contracheque.
  - **Neutro:** pequenas variações dentro de uma faixa previsível. A franquia de comida cujo resultado do mês oscila um pouco, sempre dentro do mesmo intervalo.
  - **Desfavorável:** montanha-russa. O vendedor de guarda-chuva que fatura muito no temporal e zero no sol — ou a mineradora cujo lucro depende do preço internacional do minério.
- **Pegadinha:** Previsibilidade tem preço. Empresas muito previsíveis costumam negociar a múltiplos mais altos, e as imprevisíveis parecem "baratas" justamente no pico do ciclo. E o indicador exige pelo menos três períodos de histórico — menos que isso ele não fala.

### Crescimento do Lucro
**Plano:** Profissional · **Família:** Rentabilidade · **Bom para:** ver se o negócio está expandindo o resultado

- **O que é:** A variação percentual do lucro entre o período mais recente e o anterior.
- **Na vida real:** Sua empresa lucrou R$ 100 mil no ano passado e R$ 120 mil neste: crescimento de 20%.
  - **Favorável:** crescimento acima dos pares e sustentado. Crescimento de 20% vindo depois de quatro anos estáveis vale mais que os mesmos 20% depois de dois anos de queda — o app leva isso em conta na convicção. A clínica que aumenta o resultado ano após ano com o mesmo número de consultores.
  - **Neutro:** oscilação típica do segmento, sem tendência clara. A revenda de veículos que alterna um ano bom e um ano comum, como as concorrentes da mesma avenida.
  - **Desfavorável:** queda sustentada ou estagnação crônica. A locadora de filmes físicos cujo resultado encolhe em todos os períodos desde que o streaming chegou.
- **Pegadinha:** Lucro pode subir por corte de custo, reversão de provisão, crédito tributário, venda de ativo ou mudança de critério contábil. Nenhuma dessas coisas se repete indefinidamente. Por isso este indicador convive com Crescimento da Receita.

### Crescimento da Receita
**Plano:** Profissional · **Família:** Rentabilidade · **Bom para:** medir expansão de verdade, na linha menos manipulável do relatório

- **O que é:** A variação percentual do faturamento entre o período mais recente e o anterior. Receita é a linha menos manipulável da demonstração de resultado.
- **Na vida real:** A empresa faturou R$ 1 milhão no ano passado e R$ 1,2 milhão este ano: 20% de crescimento na receita.
  - **Favorável:** faturamento crescendo de forma consistente — a empresa está vendendo mais. A rede de academias que abre unidades e aumenta o número de alunos em todas as antigas.
  - **Neutro:** crescimento na cadência do segmento. A padaria que fatura um pouco mais a cada ano, no mesmo ritmo das padarias vizinhas.
  - **Desfavorável:** receita encolhendo, ou crescendo só enquanto o lucro cai. A loja de rua que vende menos a cada trimestre porque o público migrou para o comércio online.
- **Pegadinha:** O diagnóstico está na **comparação com o lucro**: lucro crescendo mais que receita é ganho de margem (bom, mas com teto); receita crescendo mais que lucro é expansão comprando participação de mercado com margem — pode ser investimento deliberado ou destruição de valor, e só as margens dizem qual; receita caindo com lucro subindo é a combinação que mais frequentemente antecede uma reversão.

### Crescimento do EBITDA
**Plano:** Profissional · **Família:** Rentabilidade · **Bom para:** medir expansão limpa de dívida, imposto e depreciação

- **O que é:** O crescimento da geração operacional de caixa, descontadas as três decisões que não são operacionais: financiamento, regime tributário e investimento passado.
- **Na vida real:** Sua frota gera mais caixa por caminhão, mesmo que você tenha trocado financiamento caro por barato no meio do caminho.
  - **Favorável:** EBITDA crescendo acima da receita — ganho de escala, acima dos pares. A fabricante que vende 10% mais e aumenta a sobra operacional em 25% porque diluiu os custos fixos.
  - **Neutro:** EBITDA acompanhando a receita, sem ganho nem perda de eficiência. A distribuidora que cresce no mesmo ritmo do seu custo, como as do mesmo porte.
  - **Desfavorável:** EBITDA crescendo abaixo da receita — pressão de custo que ainda não chegou ao preço. A transportadora que fatura mais pagando diesel e pedágio cada vez mais caros.
- **Pegadinha:** É o degrau do meio entre receita e lucro — e é a linha que sobrevive a uma reestruturação de capital. Empresa que troca dívida cara por barata melhora o lucro sem melhorar nada da operação; o EBITDA não se deixa enganar. Quando o lucro anterior era negativo, o indicador **não calcula**: sair de −100 para −50 é "melhora de 50%", e sair de −100 para +50 daria "−150%" apesar de ser a melhor notícia possível. O app abstém em vez de projetar um número sem sentido.

### Crescimento do Patrimônio Líquido
**Plano:** Profissional · **Família:** Rentabilidade · **Bom para:** ver se a base da empresa está crescendo ou sendo consumida

- **O que é:** A taxa média anual de variação do patrimônio líquido entre o balanço mais antigo e o mais recente disponível.
- **Na vida real:** O patrimônio da família que cresce ano após ano porque sobra e é reinvestido, versus o que encolhe porque as despesas superam a renda.
  - **Favorável:** patrimônio em expansão consistente — reinvestimento de resultado. A empresa familiar que há dez anos coloca o lucro de lado e hoje tem uma base patrimonial várias vezes maior.
  - **Neutro:** crescimento modesto, comum ao grupo. A cooperativa local cujo patrimônio aumenta devagar, acompanhando apenas a inflação.
  - **Desfavorável:** contração sustentada — sinal estrutural mais grave que uma queda pontual de lucro. A empresa que distribui mais do que ganha e vai consumindo o próprio patrimônio para pagar os sócios.
- **Pegadinha:** Crescimento patrimonial muito alto pode vir de **emissão de novas ações ou cotas**, não de geração de valor orgânica — este indicador não distingue as duas causas. E para fundo imobiliário ele se abstém hoje: o app não recebe balanço patrimonial de FII do fornecedor de dados. Não é limitação do indicador, é ausência de fonte.

### Taxa de Crescimento Sustentável
**Plano:** Profissional · **Família:** Rentabilidade · **Bom para:** saber quanto a empresa pode crescer só com o que ela mesma gera

- **O que é:** O crescimento máximo que a empresa consegue financiar usando apenas o lucro que retém — sem emitir dívida nova e sem diluir acionistas com ações novas. É o retorno sobre o patrimônio vezes a fatia do lucro que fica na empresa.
- **Na vida real:** Seu salário permite poupar 30% e você reinveste essa poupança. Sua taxa de crescimento sustentável é 30% — crescer mais que isso exige empréstimo.
  - **Favorável:** capacidade de autofinanciamento alta comparada com o crescimento real. A empresa de software que cresce 15% ao ano usando só o lucro que retém, sem tomar empréstimo novo.
  - **Neutro:** cresce perto do limite que o próprio lucro sustenta. A rede de farmácias que expande no ritmo exato do que retém, sem folga nem dívida adicional.
  - **Desfavorável:** capacidade negativa — a empresa não gera lucro, logo não gera capacidade de crescer sozinha. O negócio que cresce comprando participação com empréstimo atrás de empréstimo.
- **Pegadinha:** Este indicador **não julga** — ele expõe a capacidade teórica. Se o crescimento real de receita e lucro supera consistentemente essa taxa, a empresa está financiando esse crescimento por fora (mais dívida, mais ações emitidas), o que pode ser expansão deliberada ou sinal de que o crescimento não se sustenta sozinho. A leitura é sua.

### Intensidade de Capital Humano
**Plano:** Completo · **Família:** Rentabilidade · **Bom para:** medir quanto do valor criado vai para a equipe — e o que isso diz sobre produtividade

- **O que é:** A fração do valor adicionado pela empresa distribuída como remuneração de pessoal: salários, encargos, benefícios.
- **Na vida real:** Da receita da sua consultoria, quanto vai para folha de pagamento. Se 80% vai para folha, sobra pouco para todo o resto.
  - **Favorável:** fração menor que a dos pares — mais valor criado por real pago à equipe. A gráfica automatizada que produz mais com meia dúzia de operadores.
  - **Neutro:** folha na faixa típica do segmento. A escola cujo custo com professores é a maior fatia do que ela adiciona, como as escolas do mesmo porte.
  - **Desfavorável:** folha elevada contra os pares, comprimindo margem e limitando crescimento. A consultoria que repassa quase todo o valor criado à equipe e não sobra para investir.
- **Pegadinha:** Só existe para **ação** — depende da demonstração de Valor Adicionado, então se abstém para FII, BDR, ETF e cripto. E "menor é melhor" vale como produtividade relativa, não como virtude moral: uma empresa pode ter intensidade baixa porque é automatizada, ou porque paga mal e vai perder gente.

---

## 4. Vai me pagar dinheiro recorrente?

**Família: Dividendos · 9 indicadores**

Esta família não pergunta se o negócio é bom, mas sim se ele devolve parte do que
gera para quem está do seu lado. É a família da **renda recorrente**, e a pergunta
crua por trás dela é: o pagamento que você vê hoje tem chance de durar, ou é só um
presente de saída?

O ponto central é a diferença entre **o que se paga** (dividend yield, valor) e
**o que se compromete a pagar** (regularidade, sustentabilidade). Um dividend yield
alto hoje é uma fotografia — ele não diz se a empresa tem caixa para repetir o
gesto amanhã. Por isso a família se divide em duas metades: as que medem o
pagamento em si e as que medem a confiança de que ele se repita.

### Dividend Yield
**Plano:** Básico · **Família:** Dividendos · **Bom para:** ver quanto do preço você recebe de volta por ano em dividendos

- **O que é:** A soma dos dividendos pagos nos últimos 12 meses, dividida pelo preço de hoje. É o "renda por real investido" que você recebe se segurar o ativo por um ano.
- **Na vida real:**
  - **Favorável:** rendimento alto **e sustentável**. A empresa de saneamento que devolve R$ 0,80 de cada R$ 10 de preço em dividendos todos os anos, com caixa de sobra para pagar.
  - **Neutro:** rendimento típico do segmento. A companhia que devolve R$ 0,30 por real — menos que os pares de renda, mas constante.
  - **Desfavorável:** rendimento alto **por um motivo ruim**. O fundo que paga R$ 1,20 por real porque está distribuindo patrimônio que está se desvalorizando — a conta fecha em papel, mas o caixa real está sangrando.
- **Pegadinha:** Dividend yield alto pode ser **armadilha**, não presente. Se o preço caiu forte, o yield sobe no cálculo mesmo sem a empresa pagar nada a mais — é a "pegadinha do yield alto". E há um red flag estrutural: rendimento bem acima dos pares **com payout estourado** quase sempre antecede corte de dividendo. O yield é consequência, não causa — leia junto com o Payout Ratio.

### Payout Ratio
**Plano:** Básico · **Família:** Dividendos · **Bom para:** checar se o dividendo pago cabe no lucro — a pergunta que separa renda de presente

- **O que é:** A fatia do lucro que a empresa distribui como dividendo, em vez de guardar para reinvestir. É o "quantos centavos de cada real lucrado vão para o bolso do acionista".
- **Na vida real:**
  - **Favorável:** payout na faixa saudável do tipo de negócio. A empresa madura que lucra R$ 100 e distribui R$ 40: paga bem e ainda reinveste R$ 60 em crescimento.
  - **Neutro:** payout na mediana do grupo. A concorrente que distribui R$ 45 de cada R$ 100 — no meio do caminho entre crescer e pagar.
  - **Desfavorável:** payout acima de 100% ou "estourado". A empresa que lucra R$ 100 mas distribui R$ 130 — ela está distribuindo mais do que ganha, o que só se sustenta queimando caixa ou dívida.
- **Pegadinha:** Payout alto nem sempre é mau — **FII é obrigado por lei a distribuir 95%** do resultado caixa, então o "alvo" muda completamente de tipo de ativo. E payout **muito baixo** também é um sinal: a empresa está guardando tudo, o que atrai quem busca crescimento mas frustra quem busca renda. Não existe "menor é melhor" nem "maior é melhor" absoluto — existe a faixa certa **para o tipo de ativo**, e a régua setorial é o que define essa faixa.

### Momentum de Dividendos
**Plano:** Profissional · **Família:** Dividendos · **Bom para:** ver se os dividendos estão acelerando, caindo ou estagnando nos últimos períodos

- **O que é:** A variação percentual do dividendo pago por ação entre o trimestre atual e o mesmo trimestre do ano anterior. Mede a **inércia** do pagamento — para onde ele está indo.
- **Na vida real:**
  - **Favorável:** dividendo subindo ano a ano. A empresa que no mesmo trimestre do ano passado pagou R$ 0,50 e agora paga R$ 0,65 — está **aumentando** o que entrega.
  - **Neutro:** dividendo estável, sem aceleração nem corte. A empresa que paga os mesmos R$ 0,50 há três anos — previsível, mas sem surpresa.
  - **Desfavorável:** dividendo caindo no mesmo período do ano anterior. A empresa que pagava R$ 0,80 e hoje paga R$ 0,50 — a direção está para baixo.
- **Pegadinha:** Momentum é **relativo ao mesmo trimestre do ano anterior**, não à média dos últimos doze meses. Isso isola o efeito sazonal (dividendos extras de fim de ano) e mostra a tendência de verdade. Um momentum alto pode vir de um pagamento extraordinário único — verifique se é **recorrente** antes de celebrar.

### Crescimento Anual Composto de Dividendos (CAGR) — 1 ano
**Plano:** Profissional · **Família:** Dividendos · **Bom para:** a leitura mais curta do ritmo — se o dividendo cresceu no ano que passou

- **O que é:** O ritmo anual constante que levaria o dividendo por ação de onde estava há 1 ano até onde está hoje (média geométrica sobre a janela de 1 ano). É a janela mais curta da família: sensível, reage rápido, mas é a mais distorcida por eventos únicos.
- **Na vida real:**
  - **Favorável:** o dividendo subiu no ano. No mesmo período de 12 meses atrás o pagamento era R$ 0,40 e hoje é R$ 0,48: CAGR de 20% na janela curta — está acelerando.
  - **Neutro:** quase igual ao ano anterior. Era R$ 0,40 e está em R$ 0,41: CAGR de 3% — estável, sem surpresa.
  - **Desfavorável:** caiu no ano. Era R$ 0,50 e está em R$ 0,40: CAGR de −22% — a janela de 1 ano mostra o corte recente.
- **Pegadinha:** A janela de 1 ano é a mais **volátil** das três: um pagamento extraordinário único (janeiro, fim de ano) explode a média de 1 ano sem dizer nada sobre a tendência. Use a 1a para **reagir** a mudanças recentes; use a 3a e a 5a para **julgar** a tendência de fundo.

### Crescimento Anual Composto de Dividendos (CAGR) — 3 anos
**Plano:** Profissional · **Família:** Dividendos · **Bom para:** o ritmo médio de curto prazo — a janela que separa evento único de tendência

> ⚠️ **Tier em aberto (D28 · P23, decisão do Ivan em 08/12/2026: manter em aberto).** O verbete
> fica em **Profissional** até a decisão; a ficha rápida abaixo mantém **C** porque é o que o
> código faz hoje (`"dividend_cagr_3a": Plano.COMPLETO` em `plano.py`). Os dois estão em desacordo
> **de propósito**. Para o *vídeo* da série vale o plano que o app libera hoje — Completo — porque
> é o que o assinante encontra na tela; o vídeo está na onda 3 do backlog e sobe para a onda 2 se o
> tier for rebaixado (muda `plano.py` + front + docs + este verbete). O CAGR de 1 ano é
> Profissional em todas as fontes.

- **O que é:** O ritmo anual constante que levaria o dividendo por ação de onde estava há 3 anos até onde está hoje. É a janela intermediária: filtra o ruído de um pico único, mas ainda é curta o suficiente para capturar mudança de política.
- **Na vida real:**
  - **Favorável:** ritmo alto e consistente em 3 anos. Subiu de R$ 0,40 para R$ 0,60 — CAGR de 21% ao ano composto: a política de distribuição está melhorando de verdade.
  - **Neutro:** ritmo moderado. Subiu de R$ 0,40 para R$ 0,48 — CAGR de 8%: cresce, mas devagar, dentro do esperado do grupo.
  - **Desfavorável:** ritmo zero ou negativo em 3 anos. Estagnou, ou caiu de R$ 0,60 para R$ 0,48 — CAGR de −8%: o pagamento está encolhendo ao longo do período.
- **Pegadinha:** A janela de 3 anos é a que o app usa como **padrão** da família (é a que a Nota de Dividendos usa). Ela equilibra: não é tão reativa quanto a de 1 ano nem tão "ancorada" quanto a de 5 anos. Se a 1a e a 3a divergem muito, a divergência é o sinal de que algo mudou **recentemente** — verifique se foi mudança de política ou evento único.

### Crescimento Anual Composto de Dividendos (CAGR) — 5 anos
**Plano:** Completo · **Família:** Dividendos · **Bom para:** o ritmo de fundo — o crescimento que a empresa **sustenta** ao longo do ciclo

- **O que é:** O ritmo anual constante que levaria o dividendo por ação de onde estava há 5 anos até onde está hoje. É a janela mais longa: filtra o ruído de ciclos e mostra a tendência de fundo da política de distribuição.
- **Na vida real:**
  - **Favorável:** a empresa aumentou o dividendo de forma **composta** por 5 anos. Subiu de R$ 0,30 para R$ 0,55 — CAGR de 14%: política de distribuição crescente que atravessou ciclos.
  - **Neutro:** o dividendo manteve-se estável em 5 anos. R$ 0,40 em 2021 e R$ 0,42 hoje — CAGR de 1%: previsível, mas sem crescimento real.
  - **Desfavorável:** o dividendo encolheu ao longo de 5 anos. De R$ 0,60 para R$ 0,45 — CAGR de −7%: a empresa está distribuindo menos ano após ano, e a janela longa não perdoa.
- **Pegadinha:** A janela de 5 anos é a mais **conservadora**: ela "esconde" um corte recente (um ano ruim dilui na média de 5). Se a 5a é boa mas a 1a é ruim, a leitura é "tendência boa, mas algo aconteceu agora" — a combinação das três janelas é o que o app entrega. E a 5a **só existe se houver 5 anos de histórico** de pagamento; empresa novata na bolsa não tem essa janela.

### Intervalo entre Dividendos
**Plano:** Completo · **Família:** Dividendos · **Bom para:** medir a constância do calendário de pagamento — se vem em datas previsíveis ou às cegas

- **O que é:** O espaço de tempo entre um pagamento de dividendo e o próximo. Mede a **regularidade do calendário**, não o valor. É a diferença entre "paga todo mês em 15 de fevereiro" e "paga quando quer".
- **Na vida real:**
  - **Favorável:** intervalo curto e regular. O FII que paga **todo mês**, em data fixa — o investidor sabe exatamente quando o dinheiro entra.
  - **Neutro:** intervalo moderado, com alguma variação. A empresa que paga **trimestral ou semestral**, às vezes um período se desloca — ainda previsível, mas não no relógio.
  - **Desfavorável:** intervalo longo e imprevisível. O fundo que paga de 7 em 7 meses, sem padrão — o investidor não consegue planejar em cima disso.
- **Pegadinha:** Para **FII**, intervalo mais curto (mensal) costuma ser a meta — é a convenção de mercado do fundo de renda. Para **ação**, não há expectativa de pagamento mensal, e um intervalo longo pode ser escolha legítima de gestão (guardar para reinvestir). O indicador mede **desvio da mediana da régua**, não um valor absoluto: "regular" é relativo ao que o grupo faz.

### Regularidade no Intervalo de Dividendos
**Plano:** Completo · **Família:** Dividendos · **Bom para:** checar se o calendário de pagamento é confiável — baixa variação é sinal de gestão disciplinada

- **O que é:** A variação do intervalo entre pagamentos (desvio padrão). Menos variação = mais previsibilidade. É a "fiel do calendário": não importa se paga todo mês ou todo trimestre, importa se é **no mesmo dia, sempre**.
- **Na vida real:**
  - **Favorável:** intervalo quase fixo. O FII que paga dia 10 de cada mês há 12 meses, com variação de ±1 dia — o calendário é uma âncora.
  - **Neutro:** variação moderada. Paga todo mês, mas em dias diferentes (5, 18, 3, 22) — o mês é certo, o dia não.
  - **Desfavorável:** variação alta. Paga num mês, pula dois, paga quatro, pula um — o investidor não sabe em qual mês esperar.
- **Pegadinha:** Regularidade de intervalo é **comportamento administrativo**, não financeiro. Uma empresa pode pagar em data fixa por política de mercado, mesmo sem caixa confortável — a regularidade é escolha de comunicação, não prova de sustentabilidade. Combine sempre com Payout (a sustentabilidade) e Momentum (a direção).

### Regularidade no Valor de Dividendos
**Plano:** Completo · **Família:** Dividendos · **Bom para:** checar se o valor pago é estável — o investidor de renda odeia surpresa

- **O que é:** A variação do **valor** do dividendo por ação ao longo do tempo (coeficiente de variação). Baixa variação = pagamento previsível. É a pergunta: "se eu dependo desse dinheiro, posso contar com ele ser o mesmo valor todo mês?"
- **Na vida real:**
  - **Favorável:** valor quase constante. O FII que paga R$ 0,80, R$ 0,81, R$ 0,79, R$ 0,80 — o investidor planeja a casa em cima disso.
  - **Neutro:** oscila dentro de uma faixa pequena. Paga entre R$ 0,70 e R$ 0,90 no ano — há variação, mas previsível.
  - **Desfavorável:** valor instável. Paga R$ 1,20 num mês e R$ 0,30 no seguinte — o investidor não sabe em qual mês chegar dinheiro.
- **Pegadinha:** Regularidade de **valor** é a régua mais dura para quem busca renda: um FII de papel (que investe em CRI) tem valor mais estável do que um de tijolo (que depende de aluguéis reais). E "estável" não é "crescente" — um pagamento constante de R$ 0,50 é regular mas não acompanha a inflação. Verifique se o valor está **crescendo** (Momentum) ou apenas **seguro** (Regularidade).

---

## 5. O preço cobrado é justo?

**Família: Valuation · 10 indicadores**

Esta família responde a uma pergunta diferente das anteriores: o negócio é bom —
agora, **o preço que está sendo cobrado por ele é justo?** É a família do
"custo" em vez do "negócio". Um ótimo negócio a um preço inflado ainda pode
ser um investimento ruim.

O ponto de partida é a **inversão de lógica**: nas famílias anteriores, número
maior = melhor. Aqui, em geral, **múltiplo menor = mais atrativo** — porque
você está pagando *por* algo (lucro, caixa, patrimônio), e quanto menos paga,
melhor. Essa inversão é o que confunde quem vem de Rentabilidade.

### Preço sobre Lucro (P/L)
**Plano:** Básico · **Família:** Valuation · **Bom para:** ver em quantos anos de lucro o preço de hoje se paga — o múltiplo mais citado do mercado

- **O que é:** O preço da ação dividido pelo lucro por ação. Responde: "se eu comprar a este preço e a empresa lucrar o mesmo valor todos os anos, em quantos anos o preço se recupera só com o lucro?"
- **Na vida real:**
  - **Favorável:** P/L baixo **com lucro real e consistente**. Empresa que fatura R$ 10 por ação e o mercado cobra R$ 15 por ela: P/L de 1,5 — paga em 18 meses se o lucro se mantiver.
  - **Neutro:** P/L na mediana do grupo. R$ 15 por ação com lucro de R$ 1,50 — P/L de 10, o "justo" típico do setor.
  - **Desfavorável:** P/L alto **sem justificativa de crescimento**. R$ 30 por ação com lucro de R$ 1,50 — P/L de 20, o mercado está precificando crescimento que talvez nunca venha.
- **Pegadinha:** P/L **não é comparável entre setores** — um banco opera a P/L de 4, uma tecnologia a 40, e nenhum dos dois está "certo". A régua setorial é o que torna o número lável: P/L baixo *para os pares do setor* é diferente de P/L baixo *em absoluto*. E P/L **quebra com prejuízo** (lucro negativo ou zero) — aí o múltiplo perde sentido e a família inteira de valuation pede EV/EBITDA ou EV/Receita.

### Preço sobre Valor Patrimonial (P/VP)
**Plano:** Básico · **Família:** Valuation · **Bom para:** comparar o preço com o que o patrimônio líquido da empresa realmente vale por ação

- **O que é:** O preço da ação dividido pelo valor patrimonial por ação. É a pergunta: "estou pagando acima, igual ou abaixo do que a empresa tem no balcão, ação por ação?"
- **Na vida real:**
  - **Favorável:** P/VP bem abaixo de 1 — você está pagando **menos** que o patrimônio líquido por ação. Como comprar um imóvel avaliado em R$ 500 mil por R$ 350 mil.
  - **Neutro:** P/VP na faixa típica do setor. A empresa que vale R$ 10 de patrimônio por ação e o mercado cobra R$ 12 — P/VP de 1,2, "justo" para o grupo.
  - **Desfavorável:** P/VP muito acima de 1. Pagar R$ 20 por patrimônio de R$ 10 — o mercado está cobrando um prêmio enorme por algo que não é o patrimônio.
- **Pegadinha:** P/VP baixo pode ser **o mercado dizendo que o patrimônio vai derreter**. Um banco a P/VP de 0,6 talvez esteja barata — ou talvez o mercado saiba que o lucro (e portanto o patrimônio futuro) vai cair. E P/VP só tem força para **empresa com patrimônio sólido e estável**; para empresa de tecnologia com pouco patrimônio, o P/VP perde relevância. Não é "menor é melhor" — é "menor *que o justo* é melhor", e o justo é definido pela régua.

### Valor da Empresa sobre EBITDA (EV/EBITDA)
**Plano:** Profissional · **Família:** Valuation · **Bom para:** comparar empresas com dívida e regime tributário diferentes — o múltiplo de fusões e aquisições

- **O que é:** O valor da empresa *total* (ações + dívida líquida, o "Enterprise Value") dividido pelo EBITDA. É o múltiplo que um comprador de empresa usaria: ele assume a dívida junto, então paga pelo negócio inteiro, não só pela cota.
- **Na vida real:**
  - **Favorável:** EV/EBITDA baixo **para os pares**. A empresa que o mercado valora em 5x o EBITDA quando os concorrentes negociam em 12x — está precificando desconto real.
  - **Neutro:** EV/EBITDA na mediana do setor. 10x, a mesma cadência dos pares — o mercado está tratando o negócio pela média do grupo.
  - **Desfavorável:** EV/EBITDA alto **sem crescimento para justificar**. 18x para empresa que cresce no ritmo médio do setor — o prêmio está esticado.
- **Pegadinha:** EV/EBITDA é o múltiplo **mais comparável** entre empresas e países porque neutraliza duas distorções: estrutura de dívida e regime tributário. Mas ele **quebra com EBITDA negativo ou zero** — aí, como o P/L, o indicador se abstém. E "baixo" é sempre *relativo ao grupo*: um EV/EBITDA de 6x pode ser barato para uma utility (que roda em 3x) e caro para uma tecnologia (que roda em 15x).

### Valor da Empresa sobre Receita (EV/Receita)
**Plano:** Profissional · **Família:** Valuation · **Bom para:** avaliar empresas que ainda não lucram — o único múltiplo que funciona quando o lucro é negativo

- **O que é:** O valor da empresa (Enterprise Value) dividido pela receita. É o múltiplo que **sempre existe**, porque receita positiva é a única coisa que uma empresa em prejuízo ou em ciclo de investimento pesado ainda tem para mostrar.
- **Na vida real:**
  - **Favorável:** EV/Receita baixo **para os pares**. A startup que o mercado valora em 0,5x a receita quando concorrentes de mesmo porte negociam em 3x — desconto forte.
  - **Neutro:** EV/Receita na mediana do grupo. 1,2x, a cadência do segmento — o mercado está precificando a receita pela média.
  - **Desfavorável:** EV/Receita alto **sem sinal de que a receita vira lucro**. 5x a receita para empresa que vende a 5% de margem — o mercado está pagando por crescimento que os números não sustentam.
- **Pegadinha:** EV/Receita é o múltiplo **mais grosseiro** do catálogo, de propósito: ele ignora completamente se aquela receita dá lucro. Receita de 2% de margem e de 30% de margem têm o mesmo EV/Receita, mas valor muito diferente. Por isso é ferramenta de **triagem e caso-limite** — use sempre cruzado com Margem Líquida e Margem EBITDA para saber se a receita paga.

### Valor da Empresa sobre Fluxo de Caixa Livre (EV/FCF)
**Plano:** Completo · **Família:** Valuation · **Bom para:** em quantos anos o caixa *livre* (depois de investir) pagaria o preço de comprar a empresa inteira

- **O que é:** O valor da empresa (Enterprise Value) dividido pelo Fluxo de Caixa Livre (FCF). É o múltiplo **mais rigoroso** do catálogo: combina o numerador mais honesto (a dívida que você herda) com o denominador mais honesto (o caixa que sobra *depois* de manter a operação de pé).
- **Na vida real:**
  - **Favorável:** EV/FCF baixo — poucos anos de caixa livre pagariam a empresa inteira. 6x significa que, mantendo o ritmo, o caixa que sobra compra o negócio em 6 anos.
  - **Neutro:** EV/FCF na mediana do grupo. 12x, a cadência dos pares — o mercado está pagando o "justo" para o caixa.
  - **Desfavorável:** EV/FCF alto, ou FCF negativo (múltiplo sem sentido). 30x, ou FCF negativo (a empresa queima mais do que gera) — aí o indicador se abstém, porque um múltiplo negativo não ordena nada.
- **Pegadinha:** EV/FCF e EV/EBITDA convivem porque a **diferença entre os dois é o peso do capex**. EV/EBITDA baixo com EV/FCF alto é o diagnóstico de que quase todo o EBITDA vira investimento de manutenção e não sobra caixa para o dono — empresa intensiva em capital se fazendo de barata. E com FCF no denominador, **FCF ≤ 0 não é "ruim", é sem significado** — por isso a família se abstém, diferente do FCF Yield (aqui, o FCF está no numerador e um valor negativo é resultado válido).

### Rendimento de Fluxo de Caixa Livre (FCF Yield)
**Plano:** Profissional · **Família:** Valuation · **Bom para:** ver quanto de caixa livre a empresa gera por real de valor de mercado — comparável direto com a Selic

- **O que é:** O Fluxo de Caixa Livre dividido pelo valor de mercado. É o "rendimento" do caixa que sobra, expresso como taxa — dá para comparar com a Selic, com o dividend yield e com qualquer outra alocação.
- **Na vida real:**
  - **Favorável:** FCF yield alto **em relação à Selic**. Empresa que gera R$ 0,10 de caixa por real de mercado (10%) quando a Selic está a 12% — o caixa está competindo de verdade com a renda fixa.
  - **Neutro:** FCF yield na mediana do grupo. 4%, a cadência dos pares — o mercado está precificando o caixa pela média.
  - **Desfavorável:** FCF yield baixo **ou negativo**. 1% (caro demais para o caixa que gera), ou negativo (a empresa queimou caixa no período) — o sinal é o oposto do que você quer.
- **Pegadinha:** FCF yield é a leitura **mais honesta** do catálogo: lucro é opinião contábil, dividendo é decisão da administração, mas FCF é o que **efetivamente sobrou** depois de operar e investir. Uma empresa pode sustentar dividend yield alto por anos pagando com dívida — o FCF yield enxerga isso e o dividendo não. E **FCF negativo é resultado válido**, não abstenção: a empresa queimou caixa, o yield é negativo e a direção reflete isso (cruze com Crescimento da Receita para separar empresa em dificuldade de empresa em ciclo de investimento).

### Valor Intrínseco (DCF)
**Plano:** Completo · **Família:** Valuation · **Bom para:** projetar o valor justo da empresa descontando o caixa futuro — a leitura mais completa de "quanto ela vale"

- **O que é:** O Valor Descontado de Caixa (DCF) projeta anos de Fluxo de Caixa Livre futuro, desconta pelo custo de capital, soma um valor terminal e divide pelo número de ações. O resultado é o "preço justo" — e a família compara esse preço justo com o preço de hoje.
- **Na vida real:**
  - **Favorável:** preço de hoje **abaixo** do valor intrínseco que o modelo projeta. O DCF diz que a empresa vale R$ 25 por ação e o mercado cobra R$ 18 — margem de segurança.
  - **Neutro:** preço próximo do valor intrínseco. DCF projeta R$ 20 e o mercado cobra R$ 19 — justo, sem prêmio nem desconto.
  - **Desfavorável:** preço **acima** do valor intrínseco. DCF projeta R$ 20 e o mercado cobra R$ 28 — o preço está embutindo mais do que o caixa futuro justifica.
- **Pegadinha:** O DCF é **projeto, não fato** — ele depende de premissas de crescimento, taxa de desconto e perpetuidade, e cada premissa muda o número. O app usa **tendência absoluta** (não CAGR percentual) justamente para não inventar crescimento quando o FCF é negativo ou cruza zero: se o histórico sobe, a projeção sobe; se cai, cai. Não é "valor certo" — é a leitura **mais completa e mais sensível a premissa** do catálogo. Use para comparar ativos entre si, não para cravar um número.

### Valor de Graham
**Plano:** Profissional · **Família:** Valuation · **Bom para:** a leitura mais conservadora de preço justo — o teto que a fórmula de Graham impõe

- **O que é:** A fórmula clássica de Benjamin Graham: raiz quadrada de (22,5 × lucro por ação × valor patrimonial por ação). É o preço **máximo** que satisfaz ao mesmo tempo os dois critérios que ele exigia de uma ação defensiva (P/L ≤ 15 e P/VP ≤ 1,5). Acima dele, a ação viola pelo menos um dos dois.
- **Na vida real:**
  - **Favorável:** preço de hoje **abaixo** do Valor de Graham. A fórmula diz que o teto "defensivo" é R$ 30 e o mercado cobra R$ 22 — há margem de segurança conservadora.
  - **Neutro:** preço próximo do teto. Graham diz R$ 30 e o mercado cobra R$ 31 — na linha, sem prêmio.
  - **Desfavorável:** preço **bem acima** do teto de Graham. A fórmula diz R$ 30 e o mercado cobra R$ 48 — mesmo para padrões conservadores, o prêmio está esticado.
- **Pegadinha:** O Graham é a perspectiva com **menos grau de liberdade** do catálogo: ele só olha o que já está no balanço (lucro e patrimônio) e não projeta nada. Por isso ele **convive** com o DCF sem redundância — quando os dois divergem, a divergência é a informação (o DCF aposta em crescimento futuro; o Graham, não). E o ponto neutro da escala **não é o preço igual ao valor justo**, é 1,25× o preço: o modelo exige margem de segurança *antes* de considerar o ativo neutro. É o viés conservador de Graham feito de propósito.

### PEG Ratio
**Plano:** Profissional · **Família:** Valuation · **Bom para:** checar se um P/L alto é caro de verdade ou justificado pelo crescimento

- **O que é:** O P/L dividido pelo crescimento do lucro (em pontos percentuais). Responde à pergunta que o P/L sozinho não responde: "esse P/L alto é porque a empresa é cara, ou porque ela está crescendo rápido?" PEG ≈ 1 é a referência clássica de "justo, ajustado a crescimento".
- **Na vida real:**
  - **Favorável:** PEG abaixo de 1. P/L de 12 com crescimento de 15% ao ano dá PEG de 0,80 — **mais barato** que um P/L de 10 crescendo 5% (PEG 2,0) quando você ajusta pelo crescimento.
  - **Neutro:** PEG na faixa 1 a 1,5. O mercado está pagando um prêmio moderado pelo crescimento — nem caro, nem pechincha.
  - **Desfavorável:** PEG acima de 2. O mercado está pagando caro **por** crescimento, e se o crescimento não se sustenta, o P/L que era "justo" vira caro.
- **Pegadinha:** O PEG usa **crescimento anualizado**, não o crescimento do último período — uma empresa que cresceu 50% num ano atípico tem PEG enganoso. E o PEG **herda o defeito do P/L**: ele quebra com lucro negativo ou crescimento zero. É a ponte entre "quanto custa" (Valuation) e "para onde vai" (Crescimento) — use as duas famílias juntas.

### Capitalização de Mercado
**Plano:** Básico · **Família:** Valuation · **Bom para:** medir o porte da empresa — o quanto o mercado cobra por ela em absoluto

- **O que é:** O valor total da empresa no mercado: preço por ação × número de ações. É a medida de **porte**, não de "justo" — mas porte e risco andam juntos (empresa maior costuma ter mais liquidez, mais cobertura de analistas e acesso a crédito).
- **Na vida real:**
  - **Favorável:** porte **para o setor** (não em absoluto). A empresa de educação que vale R$ 800 milhões — grande *para o seu segmento*, ainda que pequena para o mercado.
  - **Neutro:** porte na mediana do grupo. R$ 300 milhões, a cadência dos pares — o mercado a trata pelo tamanho típico do setor.
  - **Desfavorável:** porte muito pequeno **para o grupo**. R$ 30 milhões quando os concorrentes estão em R$ 500 milhões — o "menor" aqui não é bom, é sinal de que o mercado não está dando escala ao negócio.
- **Pegadinha:** Capitalização **não é um indicador de qualidade** — é um indicador de *porte*. E "maior" nem sempre é "melhor": empresa pequena de um setor de nicho pode ser muito melhor que empresa grande de um setor em declínio. A régua setorial é o que lê o porte *para os pares*, não em absoluto — um banco médio vale mais que a maior empresa de educação, e a comparação justa é dentro da bolha certa.

---

## 6. Quanto do lucro vai para o futuro do negócio?

**Família: Caixa e Investimento · 3 indicadores**

Esta família pergunta: dos reais que a empresa gera, quantos são **gastos para
fazer o negócio crescer ou se manter**, em vez de ir para o acionista ou para o
banco? É a leitura do **investimento em capital** — capex e o que financia.

### CAPEX sobre Receita
**Plano:** Profissional · **Família:** Caixa e Investimento · **Bom para:** medir a intensidade de capital em relação ao que a empresa fatura

- **O que é:** O quanto a empresa investe em ativos fixos (maquinários, galpões, tecnologia) para cada real de receita. Mede o "peso" do negócio: é capital-light (pouco ativo por real faturado) ou capital-intensivo (muita máquina por real vendido).
- **Na vida real:**
  - **Favorável:** intensidade baixa — capital-light. A empresa de software que investe R$ 5 em infraestrutura para cada R$ 100 faturados: quase nada para manter o negócio rodando.
  - **Neutro:** intensidade típica do grupo. A indústria que investe R$ 15 por R$ 100 de receita — a cadência do setor.
  - **Desfavorável:** intensidade alta — capital-intensivo. A siderúrgica que precisa investir R$ 40 por R$ 100 faturados: cada real novo de negócio exige muito dinheiro parado em máquina.
- **Pegadinha:** "Menor é melhor" vale como **eficiência**, não como virtude: uma empresa com capex quase zero pode estar **subinvestindo** e perdendo espaço para quem investe. E a régua setorial é decisiva: capex de 2% é absurdo para indústria e normal para software.

### CAPEX sobre Fluxo de Caixa Operacional
**Plano:** Profissional · **Família:** Caixa e Investimento · **Bom para:** ver se o próprio caixa da operação paga o investimento — a pergunta de sustentabilidade

- **O que é:** O quanto do caixa gerado pela operação (FLOP) a empresa destina a investimentos em capital. É a pergunta de **autonomia**: o negócio paga suas próprias máquinas, ou precisa de fora para se manter?
- **Na vida real:**
  - **Favorável:** caixa cobre o investimento com folga. A empresa gera R$ 100 de caixa operacional e investe R$ 20 — sobra R$ 80 para dívida, dividendo e colchão.
  - **Neutro:** caixa cobre com restrição. Gera R$ 100 e investe R$ 70 — paga, mas quase não sobra.
  - **Desfavorável:** investimento maior que o caixa gera. Gera R$ 100 e precisa investir R$ 120 — a operação **não banca** o próprio crescimento, e a diferença vem de dívida ou de diluição.
- **Pegadinha:** O oposto desta família: aqui **maior é pior** (inverso). E o denominador (FLOP) pode ser zero ou negativo — aí o indicador se abstém, porque dividir por caixa negativo não produz número legível.

### Perfil de Financiamento
**Plano:** Profissional · **Família:** Caixa e Investimento · **Bom para:** checar se a empresa está pagando dívida ou captando capital — a direção do caixa com terceiros

- **O que é:** O fluxo de caixa com financiamento (dívida e capital) normalizado pelo patrimônio. Negativo = está **pagando** dívida; positivo = está **captando** capital (emitindo dívida ou ações).
- **Na vida real:**
  - **Favorável:** perfil pagando dívida. O caixa flui para **quitar** compromissos — a estrutura está se desalavancando com o próprio resultado.
  - **Neutro:** faixa neutra. Nem pagando agressivamente nem captando — a estrutura se mantém estável.
  - **Desfavorável:** captando capital em ritmo crescente. O caixa vem **de fora** (mais dívida, mais ações emitidas) — sinal de alavancagem crescente, a não ser que esteja financiando crescimento real.
- **Pegadinha:** "Captando" nem sempre é mau — empresa em fase de crescimento **deliberado** capta para investir. A leitura é **contexto**: captação alta com capex alto e receita crescendo é expansão; captação alta com capex baixo é sinal de que o caixa da operação não fecha.

---

## 7. Quanto do lucro fica com o governo?

**Família: Tributos e Retenção · 3 indicadores**

Esta família separa a fatia do valor que a empresa adiciona e que vai para o
governo (impostos e contribuições), e a fatia que fica na empresa para
reinvestir. É a leitura de **eficiência fiscal** e de **autofinanciamento**.

### Alíquota Efetiva de IR
**Plano:** Profissional · **Família:** Tributos e Retenção · **Bom para:** checar o percentual *real* de IR pago — que pode ser bem menor que a alíquota nominal por benefícios e incentivos

- **O que é:** O imposto de renda efetivamente pago, dividido pelo lucro antes dos impostos. É a alíquota *de verdade* que sai do bolso, que pode diferir muito da alíquota nominal (34% no Brasil) por incentivos, regimes e créditos.
- **Na vida real:**
  - **Favorável:** alíquota efetiva bem abaixo da nominal — eficiência fiscal. A empresa que lucra R$ 100 mas paga R$ 14 de IR: alíquota de 14%, muito abaixo dos 34% nominais, por benefícios do setor.
  - **Neutro:** alíquota na faixa típica. Paga R$ 25 por R$ 100 de lucro — 25%, dentro da faixa normal brasileira (nominal 34%).
  - **Desfavorável:** alíquota **acima** da nominal — algo está drenando o lucro. Paga R$ 38 por R$ 100: além do imposto, tem provisão, multa ou regime desfavorável comendo resultado.
- **Pegadinha:** A alíquota efetiva **só existe com lucro positivo** — com prejuízo, o "imposto sobre lucro" não faz sentido e o indicador se abstém. E alíquota muito baixa pode ser **incentivo** (bom) **ou** sinal de que a empresa vive de benefício fiscal que pode acabar (arriscado).

### Carga Tributária Efetiva
**Plano:** Completo · **Família:** Tributos e Retenção · **Bom para:** medir a fatia do valor adicionado que vai para impostos e contribuições — a pressão fiscal real do negócio

- **O que é:** Os impostos e contribuições declarados, divididos pelo valor adicionado (a riqueza nova que a empresa gera). Mede a **carga** que o Estado tira da riqueza criada.
- **Na vida real:**
  - **Favorável:** carga baixa — o Estado retira pouco do que a empresa adiciona. A empresa que gera R$ 100 de valor adicionado e paga R$ 15 de tributos: 15%, benefício fiscal ou setor favorecido.
  - **Neutro:** carga típica para empresa brasileira. Paga R$ 30 por R$ 100 — 30%, dentro do intervalo normal de 20–45%.
  - **Desfavorável:** carga alta — a pressão fiscal come a rentabilidade. Paga R$ 50 por R$ 100 — 50%, a cada real novo, metade vai para o governo.
- **Pegadinha:** Só existe para **ação** — depende da Demonstração do Valor Adicionado (DVA), que FII, BDR e ETF não têm; se abstém para esses. E carga alta não é sempre "mau": em setor regulado, parte da carga é **estável e previsível** — o perigo é a carga que sobe além do que o preço repassa.

### Taxa de Retenção
**Plano:** Completo · **Família:** Tributos e Retenção · **Bom para:** ver a fatia do valor adicionado que a empresa guarda para si — a capacidade de se autofinanciar

- **O que é:** Os lucros retidos divididos pelo valor adicionado. É a **fatia que fica** na empresa para reinvestir, em vez de ir para acionistas, governo ou terceiros.
- **Na vida real:**
  - **Favorável:** retenção alta — a empresa guarda bastante do que adiciona para reinvestir. Retém R$ 40 de R$ 100 de valor adicionado: tem fôlego para crescer com o próprio caixa.
  - **Neutro:** retenção no equilíbrio saudável. Retém R$ 20 por R$ 100 — reinveste o justo, nem demais nem de menos.
  - **Desfavorável:** retenção muito baixa — a empresa distribui quase tudo e cresce por dívida. Retém R$ 5 por R$ 100: não tem capital próprio para o próximo passo.
- **Pegadinha:** E o oposto do "quanto distribui": aqui **maior tende a ser melhor** (em contexto de crescimento), mas retenção **alta demais** também é um sinal — a empresa está guardando demais e não distribuindo nem para os donos. É a mesma faceta que a família de Dividendos lê do outro lado (payout): retenção = 1 − payout.

---

## 8. FII: o que o fundo tem dentro?

**Família: FII — Portfólio · 4 indicadores**

Esta família **só existe para fundo imobiliário** — os quatro indicadores se
abstêm para ação, BDR e ETF, porque não há portfólio imobiliário por trás de
outra coisa. A pergunta de uma FII não é "quanto lucra", é "o que ele **possui**
e como isso se comporta".

### Tijolo vs Papel (Composição do Portfólio)
**Plano:** Básico · **Família:** FII — Portfólio · **Bom para:** a primeira pergunta de quem compra FII: o fundo tem imóveis físicos ou instrumentos financeiros?

- **O que é:** A diferença entre FII de **tijolo** (o fundo possui imóveis físicos e recebe aluguel) e FII de **papel** (o fundo investe em CRI, cotas de outros FIIs e ações do setor — papéis que rendem, mas não são imóveis). A resposta muda o **perfil de risco inteiro**.
- **Na vida real:**
  - **Favorável:** composição alinhada com o que você busca. Fundo de tijolo bem diversificado: aluguéis reais, liquidez de imóvel físico — para quem quer renda de aluguel.
  - **Neutro:** mix equilibrado. Um pedaço de tijolo, um pedaço de papel: nem o risco puro de vacância nem o risco puro de crédito de título.
  - **Desfavorável:** composição que não casa com o seu objetivo. Fundo de papel 100% em CRI para quem queria renda de aluguel: a "renda" vem de título de dívida, não de imóvel — exposição a risco de crédito do emissor, não de vacância.
- **Pegadinha:** Tijolo e papel **não são bons nem maus** — são **exposições diferentes**. Tijolo: risco de vacância, inadimplência de locatário e iliquidez do imóvel. Papel: risco de crédito do emissor do título (sem cobertura do Fundo Garantidor de Créditos) e marcação a mercado mais volátil. O indicador só classifica; a escolha de perfil é sua.

### Diversificação de Imóveis
**Plano:** Profissional · **Família:** FII — Portfólio · **Bom para:** medir o quanto a receita do fundo depende de poucos imóveis — concentração é risco

- **O que é:** A concentração da receita do fundo em poucos imóveis, medida pelo Índice Herfindahl-Hirschman. Quanto mais a receita vem de um único imóvel-âncora, maior o risco de **um evento** (vacância súbita, sinistro, rescisão do locatário principal) derrubar a distribuição inteira.
- **Na vida real:**
  - **Favorável:** fundo bem diversificado. 30 imóveis com participação similar — a perda de um não abala a receita.
  - **Neutro:** concentração moderada. 12 imóveis, com dois respondendo por 30% da receita — há âncora, mas não dependência.
  - **Desfavorável:** fundo concentrado. Um único shopping responde por 40% da receita — se esse locatário-âncora sair, o fundo inteiro sente.
- **Pegadinha:** Diversificação tem **teto**: fundo com centenas de imóveis minúsculos pode ser **excessivamente** fragmentado (imóveis pequenos, aluguel baixo, gestão cara). E concentração alta **nem sempre é ruim** — um âncora-âncora bem localizado e com contrato longo pode ser ativo, não passivo. O índice mede concentração; o julgamento de "boa" ou "ruim" depende do que está concentrado.

### Cap Rate (Retorno sobre Patrimônio)
**Plano:** Profissional · **Família:** FII — Portfólio · **Bom para:** checar se o fundo rende bem **em relação ao que possui** — e não só em relação ao que o mercado está cobrando

- **O que é:** A taxa de capitalização: o retorno de renda do fundo **relativo ao seu valor patrimonial**, e não ao preço de mercado. Reconstruído como dividend yield dividido pelo P/VP — a fórmula cancela o preço e sobra "renda anual por real de patrimônio".
- **Na vida real:**
  - **Favorável:** cap rate alto — o fundo entrega renda boa **para o patrimônio que tem**. Rende 9,5% do valor patrimonial: mesmo que a cota tenha caído, a **renda** sobre o patrimônio é forte.
  - **Neutro:** cap rate na faixa típica. 7% do patrimônio — a cadência normal do mercado de FII de tijolo.
  - **Desfavorável:** cap rate baixo — a renda em relação ao patrimônio está esticada. 3%: o fundo paga pouco sobre o que possui, o mercado está precificando a cota acima do valor patrimonial.
- **Pegadinha:** É a **prova contra a armadilha de valor barato**. Um FII pode ter dividend yield aparentemente bom **só porque a cota caiu** (o preço no denominador desabou) — o cap rate ajuda a checar se esse rendimento também bate com o **patrimônio** declarado. Se o yield é bom mas o cap rate é ruim, a "renda" é consequência de queda de preço, não de melhor gestão.

### Vacância do Portfólio
**Plano:** Completo · **Família:** FII — Portfólio · **Bom para:** medir quanto da receita *potencial* do fundo está em risco por imóveis vagos

- **O que é:** A taxa de vacância de cada imóvel, **ponderada pela participação** de cada um na receita do fundo. O que importa não é quantos imóveis estão vazios, é **quanto da receita** está exposta a um vazio.
- **Na vida real:**
  - **Favorável:** vacância baixa. 3% da receita potencial vazia — a operação está cheia e a renda está protegida.
  - **Neutro:** vacância normal de operação. 10% vazia — dentro do intervalo típico de 5–15% do mercado.
  - **Desfavorável:** vacância preocupante. 20% da receita potencial vazia — quase um quarto da renda que deveria estar entrando, não está.
- **Pegadinha:** A ponderação pela participação de receita é a parte que separa "números bonitos" de "números de verdade": um imóvel pequeno 100% vago **não** deve pesar o mesmo que o imóvel-âncora vago — e o indicador pondera por receita, então pesa. E **vacância não é inadimplência**: o imóvel pode estar ocupado (não vago) mas com o locatário atrasando — o app não mede inadimplência porque o fornecedor não fornece esse dado (o modelo tem o campo, mas ele nunca é preenchido).

---

## 9. Já existe uma nota que junta vários indicadores?

**Família: Notas Compostas · 5 indicadores**

Esta família não mede nada novo — ela **combina** indicadores que você já viu nas
famílias anteriores numa nota de 0 a 100. É a "leitura rápida" para quem não quer
cruzar sete números na mão. E é a família que vem por último de propósito: ela só
faz sentido depois de entender **o que está sendo juntado**.

As notas **não entram na pontuação da Lista de Ativos** da mesma forma que os
indicadores puros — elas são o resultado de uma decisão de produto (quais entram,
quais pesos). O app as expõe para consulta; a convicção agregada é a média das
convicções dos componentes, o que captura **quantos** dos indicadores de origem
conseguiram calcular com qualidade.

### Nota de Qualidade (Quality Score)
**Plano:** Completo · **Família:** Notas Compostas · **Bom para:** ver o quão bem a empresa é *operada e financiada* — a nota de qualidade, não de preço

- **O que é:** Junta três indicadores numa única nota de "qualidade" do negócio: **Qualidade do Lucro** (o lucro é apoiado em caixa real?), **ROIC** (o capital investido é bem alocado?) e **Cobertura de Juros** (a operação sozinha paga o custo da dívida?). Cada um vira nota 0–100 e é combinado em média ponderada pela convicção.
- **Na vida real:**
  - **Favorável:** nota alta — os três componentes apontam para um negócio sólido. Lucro com caixa por trás, capital bem alocado e juros pagos com folga: qualidade do "A".
  - **Neutro:** nota mediana. Dois dos três indicadores apontam bem, um é fraco — a qualidade é parcial, com uma areia no relógio.
  - **Desfavorável:** nota baixa. Lucro sem caixa, capital mal alocado e juros apertando — a qualidade está deteriorando nas três frentes.
- **Pegadinha:** A nota **não é média simples** — componentes sem dado (convicção zero) não distorcem a nota, e o indicador se abstém se **todos** os três estão sem dado. E "qualidade" aqui é **operação e financiamento**, não preço — se você quer "caro ou barato", a nota certa é a Valuation.

### Nota de Saúde Financeira
**Plano:** Completo · **Família:** Notas Compostas · **Bom para:** a pergunta de choque — essa empresa sobrevive a uma recessão ou a um aperto de crédito?

- **O que é:** Junta três indicadores de solvência numa única nota: **Dívida sobre Patrimônio** (quanto da estrutura é dívida), **Dívida sobre EBITDA** (em quantos anos de caixa a dívida se paga) e **Cobertura de Juros** (a operação paga os juros com folga?). É a versão composta da família 1, em nota única.
- **Na vida real:**
  - **Favorável:** nota alta — estrutura confortável. Pouca dívida, que se paga em poucos anos de caixa, e juros pagos com folga: a empresa aguenta um aperto.
  - **Neutro:** nota mediana. A estrutura fecha, mas sem margem larga — um choque forte pode apertar.
  - **Desfavorável:** nota baixa — a estrutura é frágil. Muita dívida, que levaria anos para quitar, e a operação já mal cobre os juros: em recessão, o aperto vem rápido.
- **Pegadinha:** A **Cobertura de Juros** aparece em duas notas (Qualidade e Saúde Financeira) de propósito — ela mede uma faceta de eficiência **e** uma de risco de solvência. Não é duplicação de erro, é o único componente que serve aos dois.

### Nota de Dividendos (Score Dividendo)
**Plano:** Completo · **Família:** Notas Compostas · **Bom para:** a leitura rápida de "essa empresa paga bem e com sustentabilidade?"

- **O que é:** Junta quatro indicadores de renda numa nota: **Dividend Yield** (o rendimento atual), **Payout Ratio** (a sustentabilidade), **CAGR de Dividendos** (o crescimento histórico) e **Momentum de Dividendos** (a aceleração recente). É a versão composta da família 4.
- **Na vida real:**
  - **Favorável:** nota alta — os quatro componentes apontam renda boa. Yield alto, payout sustentável, dividendo crescendo e acelerando: renda que se mantém e sobe.
  - **Neutro:** nota mediana. Yield bom mas payout estourado, ou dividendo estável mas sem crescimento: renda presente, com uma dúvida no horizonte.
  - **Desfavorável:** nota baixa. Yield alto por queda de preço, payout estourado, dividendo caindo e desacelerando: a renda que você vê hoje é a que mais cedo ou mais tarde se corta.
- **Pegadinha:** A nota **mapeia o payout em formato triangular**: tanto payout muito baixo (a empresa não distribui) quanto muito alto (distribui mais do que lucra) reduzem a nota — o pico fica no alvo do tipo de ativo (ação madura vs FII obrigando 95%). Não é "maior é melhor", é "no ponto certo para o que você busca".

### Nota de Futuro (Score Futuro)
**Plano:** Completo · **Família:** Notas Compostas · **Bom para:** a leitura rápida de "essa empresa está crescendo?"

- **O que é:** Junta quatro indicadores de crescimento numa nota: **Crescimento da Receita**, **Crescimento do Lucro**, **Crescimento do EBITDA** e **PEG Ratio**. É a versão composta da família 3 (do lado de crescimento).
- **Na vida real:**
  - **Favorável:** nota alta — os quatro apontam crescimento real. Receita, lucro e caixa operacional expandindo, e o PEG ajustado dizendo que o preço não está cobrando prêmio enorme por isso.
  - **Neutro:** nota mediana. Crescimento estável, mas o PEG diz que o preço já embutiu boa parte do que vem — crescimento sem desconto.
  - **Desfavorável:** nota baixa. Receita parada, lucro encolhendo e EBITDA sem expansão — a "nota do futuro" está apontando para trás.
- **Pegadinha:** A nota **não projeta nada** — ela junta os crescimentos *realizados* com o PEG. Se a empresa "cresceu" no último período por evento único (venda de ativo, provisão revertida), a nota herda esse ruído. O PEG é a âncora: ele pergunta se o **preço** está de acordo com o crescimento, e é o que separa "está crescendo" de "está crescendo e já está caro por causa disso".

### Nota de Valuation
**Plano:** Completo · **Família:** Notas Compostas · **Bom para:** a leitura rápida de "esse ativo está caro ou barato?"

- **O que é:** Junta três múltiplos de preço numa nota: **PEG Ratio** (P/L ajustado ao crescimento), **EV/EBITDA** (o múltiplo operacional, comparável entre estruturas de dívida) e **P/VP** (preço sobre patrimônio). Cada um pega um ângulo diferente de "caro vs barato" — crescimento, operação e patrimônio.
- **Na vida real:**
  - **Favorável:** nota alta — os três múltiplos apontam desconto. PEG ajustado, EV/EBITDA baixo para os pares e P/VP abaixo do justo: o preço está embutindo pouco.
  - **Neutro:** nota mediana. Os três múltiplos se equilibram — nem prêmio, nem desconto claro.
  - **Desfavorável:** nota baixa. PEG esticado, EV/EBITDA caro e P/VP acima do patrimônio: o preço está precificando mais do que os números sustentam.
- **Pegadinha:** Quando os três múltiplos **concordam**, a nota fica mais extrema **e mais confiável** (convicção mais alta); quando **divergem** (um diz barato, outro diz caro), a nota tende ao centro e a convicção cai — a divergência entre ângulos é a informação, não um bug. E se **todos** os três estão sem dado (comum quando o fornecedor não envia PEG ou EV/EBITDA prontos), a nota se abstém.

---

## Ficha rápida — os 66 por objetivo

| Objetivo | Indicador | Plano |
|---|---|---|
| 1 · Prejuízo grave | Dívida sobre Patrimônio · Cobertura de Juros · Dívida sobre EBITDA · Dívida Líquida sobre EBITDA · Liquidez Corrente · Liquidez Seca · Altman Z-Score · Dependência de Capital de Terceiros | B · B · P · P · P · P · P · C |
| 2 · Entrar e sair | Liquidez · Giro de Negociação · Beta · Amplitude Anual · Liberdade de Negociação · Volume Financeiro · Movimentação Financeira | B · B · B · P · C · C · C |
| 3 · Negócio bom | ROE · ROIC · Margem Operacional · Margem Bruta · Margem Líquida · Margem EBITDA · ROA · Giro do Ativo · Lucro por Ação · Qualidade do Lucro · Previsibilidade de Lucro · Crescimento do Lucro · Crescimento da Receita · Crescimento do EBITDA · Crescimento do Patrimônio · Crescimento Sustentável · Capital Humano | B · C · B · B · B · B · P · P · B · P · P · P · P · P · P · P · C |
| 4 · Renda recorrente | Dividend Yield · Payout Ratio · Momentum de Dividendos · CAGR 1 ano · CAGR 3 anos · CAGR 5 anos · Intervalo entre Dividendos · Regularidade no Intervalo · Regularidade no Valor | B · B · P · P · C · C · C · C · C |
| 5 · Preço justo | P/L · P/VP · EV/EBITDA · EV/Receita · EV/FCF · FCF Yield · DCF · Graham · PEG · Capitalização | B · B · P · P · C · P · C · P · P · B |
| 6 · Investimento | CAPEX/Receita · CAPEX/Fluxo Operacional · Perfil de Financiamento | P · P · P |
| 7 · Governo | Alíquota Efetiva de IR · Carga Tributária · Taxa de Retenção | P · C · C |
| 8 · FII | Tijolo vs Papel · Diversificação de Imóveis · Cap Rate · Vacância | B · P · P · C |
| 9 · Notas | Qualidade · Saúde Financeira · Dividendos · Futuro · Valuation | C · C · C · C · C |

**Legenda:** B = Básico · P = Profissional · C = Completo.

**Totais desta ficha: Básico 17 · Profissional 28 · Completo 21** — iguais a
`PLANO_MINIMO_POR_INDICADOR_FUNDAMENTALISTA` (`plano.py`). É também a divisão das 3 ondas do
backlog. A única linha em desacordo com o verbete correspondente é **CAGR 3 anos** (a ficha diz
`C`, o verbete diz Profissional): desacordo deliberado, registrado em D28 · P23.

> Esta ficha é o **mapa de onde cada indicador mora**, não a definição. A
> definição, os exemplos de "Na vida real" e a "Pegadinha" estão nas seções acima.

---

## Um aviso final sobre o que este guia **não** é

Este guia explica **o que cada número mede** e **como o app posiciona o ativo em
relação aos pares**. Ele **não** diz "compre" nem "venda", **não** promete
rentabilidade e **não** aponta ativo como oportunidade.

- O **sinal é seu**: o app informa o modelo matemático dos indicadores que **você**
  escolheu. Duas pessoas abrem a mesma tela e veem rankings diferentes — e as
  duas estão certas, porque cada uma está perguntando o que *ela* decidiu
  valorizar.
- **"Favorável" / "desfavorável"** neste guia significam "o modelo aponta a seu
  favor comparado aos pares" — nunca "compre" / "venda".
- Fundamentalista forma **carteira** (o que ter); técnico trata de **momento**
  (quando). Não misture as duas perguntas numa única decisão.
- Este conteúdo **não é recomendação de investimento**. É educação sobre o que
  cada medida diz — a decisão, a ordem e o peso são seus.
