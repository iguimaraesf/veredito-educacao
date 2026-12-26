# Práticas — Veredito Educação

> Este arquivo é lido automaticamente no início de cada sessão.
> Valores sobre fatos. Práticas sobre decisões.

---

## Produto e Conteúdo

### Marca de terceiro não entra no produto nem no conteúdo

**Prática:** nenhum nome de método de terceiros aparece em coluna de tabela, selo,
indicador, título, descrição ou material de apoio. O Veredito mostra o que **mede**,
com nome descritivo do que foi medido.

**Valor:** "B.A.S.E." e "BEST/BESST" são propriedade intelectual alheia; o nome é o
produto deles, e a atribuição implícita transfere a autoridade deles para nós. Saída
do B.A.S.E.: 08/12/2026, D31 em `docs/DECISOES.md`.

**Não fazer:** renomear um selo de terceiro para sigla nossa mantendo a
funcionalidade — preserva o problema com nome novo.

---

### Selo de risco exige medição do ativo, não do rótulo dele

**Prática:** indicado exibido na tabela é calculado a partir de dado do próprio ativo
(série de preço, fundamental). O rótulo nunca é juízo sobre o risco do usuário.

**Valor:** a antiga categoria B.A.S.E. era casamento de **texto** de `setor`/
`industria` do provedor: um FII de tijolo aparecia como "S" pelo rótulo do setor, sem
nada no preço que sustentasse a promessa. A estabilidade já está medida por
`amplitude_anual` e `beta`.

**Não fazer:** prometer estabilidade, segurança ou menor risco com base em categoria
de setor. Regra inviolável 9: métrica mede compreensão e uso, nunca o lucro — e
também nunca o risco — do usuário.

---

### O que sai do app sai do conteúdo, e o conteúdo cita só o que existe

**Prática:** quando um recurso some, varra os materiais que o citam
(`marketing/producao/recursos/`, roteiros, planos de aula, descrições de vídeo) e
corrija a lista de colunas/recursos. Material de referência
(`RITUAIS_INDICADORES_FUNDAMENTALISTAS.md`, `SERIE_INDICADORES.md`) descreve o app
**de hoje**.

**Valor:** o guia de rituais descrevia colunas cliquáveis do screener — incluindo uma
que não existe mais. Conteúdo desatualizado vira promessa que o produto não cumpre
quando o espectador abre o app.

**Não fazer:** deixar recurso removido em guia de produção, nem gravar vídeo que
mostra a tela com a coluna antiga sem revisar material já produzido.

---

### O conteúdo nomeia o que o produto mostra

**Prática:** título, ficha do roteiro e o nome dito em voz alta usam o rótulo que aparece
na tela (`nomesIndicadores.ts`). Conceito que não tem verbete no catálogo não vira vídeo da
série; vira aproximação dentro do vídeo de um indicador que existe.

**Valor:** o material que o Ivan trouxe em `docs/temp` falava em "ROI", "giro de estoque" e
"sazonalidade". O app tem **ROIC**, **Giro do Ativo** e **Previsibilidade de Lucro**. Quem
chega pelo link do indicador e não encontra o nome na tela perde a razão do vídeo.
D32 §2 em `docs/DECISOES.md`.

**Não fazer:** criar vídeo de conceito solto para cobrir lacuna do catálogo, nem manter no
roteiro o nome do rascunho porque "é mais fácil de entender".

---

### Formato fixo é o que torna a gravação barata

**Prática:** os mesmos 9 blocos, na mesma ordem, em todo vídeo da série, com tempo por bloco.
Grava-se **em lote por família** (3–8 indicadores por sessão), e cada take rende o vídeo de
5:00 e o corte de 1:55. A publicação intercala famílias; a playlist organiza por família.

**Alvo é a soma dos blocos, não o número redondo prometido.** O plano declarava 5:05 / 2:00,
mas a soma dos tempos por bloco é 5:00 / 1:55 (conferido ao escrever o primeiro roteiro,
10/12/2026). O roteiro bate a soma; o que passar disso na publicação é tolerância de edição
(pausas, cartaz) e fica registrado como tolerância — não se compensam 5 segundos dentro dos
blocos. `SERIE_INDICADORES.md` §6.

**Valor:** 66 vídeos deixam de ser 66 decisões criativas e viram 66 preenchimentos de um
modelo. É também o que dá ao espectador a previsibilidade que substitui o gancho de episódio
(D32 §1: vídeo independente, sem "episódio anterior"). `SERIE_INDICADORES.md` §6 e §8.

**Não fazer:** variar a estrutura vídeo a vídeo "para não ficar repetitivo" — repetitivo é o
que permite gravar oito de uma vez e maratonar por família.

---

### Fala se mede bloco por bloco, antes de escrever o texto corrido

**Prática:** terminado o bloco, contar as palavras da coluna Áudio (**`py tools/count_indicator_words.py
<ROTEIRO.md>`**) e conferir a **duração derivada** — palavras ÷ **~120 palavras/minuto**, arredondada a
5 s — contra o tempo nominal do bloco; registrar a tabela (com a coluna **Palavras/60 s**) no roteiro.
**150 ppm é régua de escrita, não taxa de locução:** o take real do ROE v1 deu 749 palavras em 6:15
(≈119 ppm), e foi por isso que a série estourou 5 min. Bloco acima de **130 palavras nos seus 60 s**
fecha com **uma linha que só o lettering diz** (a cartela existe, a fala sai), e a ordem de corte é
declarada no roteiro. Bloco curto **é uma ideia**, não duas. Banda da série recalibrada (D35,
12/12/2026): **520–640 palavras faladas** ≈ 4:20–5:20 reais.

**Valor:** o ROE reescrito sob essa régua fechou **578 palavras / 5:05 nominal** com as nove funções
de bloco intactas. O roteiro v1, medido a 150 ppm, aparentava caber em 5:00 e gravou 6:15. O rascunho
apagado de `IND-F3-03-MARGEM-BRUTA` media só o total, no fim — é o momento em que o estouro aparece e
a única saída disponível é cortar função de bloco, que é o que o ritual não permite. Registrar a
tabela também dá a folga explícita onde ela é necessária: o bloco de exemplo tem números a ler na tela.

**Não fazer:** escrever os 9 blocos e medir só o total do texto corrido; nem resolver estouro
encurtando a cartela que é a função do bloco.

---

### Exemplo de bloco 5 se reserva por indicador e se registra ao usar

**Prática:** ao escrever um roteiro da série, escolher o exemplo no
`BANCO_EXEMPLOS_MICRONEGOCIOS.md` e **marcá-lo na §4 (registro de exemplos consumidos)** com os
números usados. O mesmo **personagem** pode voltar (o motoboy, o marido de aluguel); o que não
volta é a **mesma situação com os mesmos números**.

**Valor:** são 66 vídeos com um banco de ~50 atividades. Sem registro, dois roteiros escritos em
sessões diferentes escolhem a mesma barraca e a mesma conta de R$ 4 mil, e a série parece
repetição — que é exatamente o que a playlist não perdoa. O registro também protege contra o
draft antigo: `docs/temp/02-roi-roic.md` usa a mesma impressora 3D do ROE com "ROI de 20% ao
mês" e "se paga em 5 meses", formulação que a linha editorial não permite.

**Não fazer:** reaproveitar o número de um vídeo anterior, nem dizer payback em meses como se
fosse o que espera o espectador.

---

### Arte de família: a mesma conta é a mesma arte, exportada em camadas

**Prática:** quando dois ou mais indicadores da família são a **mesma conta cortada em pontos
diferentes**, desenhar uma arte só e exportar os recortes. A **escada das margens** (barra de
R$ 100 em quatro estados: vendida → bruta → operacional → líquida) nasce no
`IND-F3-02-MARGEM-OPERACIONAL/NOTAS_EDICAO.md`: o da Margem Bruta mostra os estados 1→2, o da
Margem Líquida mostra os quatro. Os pedaços têm **proporção real dos números ditos no bloco 5**
(produto 40 · operar 30 · sobra 30 = os 30% do vídeo).

**Valor:** a série tem 66 vídeos e um orçamento de arte por família, não por vídeo. Uma arte em
camadas custa uma vez e dá coerência visual entre vídeos que a pessoa assiste fora de ordem —
ela reconhece a barra antes de reconhecer o indicador. Barra decorativa, ao contrário, obriga a
refazer arte a cada roteiro e ensina o contrário do que o vídeo diz.

**Não fazer:** desenhar uma arte nova por indicador quando a conta é a mesma; nem usar barras
proporcionais só na aparência, desconectadas dos números falados no bloco.

---

### Roteiro de série se escreve um por vez, sob pedido

**Prática:** escreve **um** roteiro completo (ROTEIRO + CHECKLIST + NOTAS_EDICAO), entrega, e espera
o pedido do próximo. Não abrir o roteiro seguinte "aproveitando o embalo" da mesma sessão.

**Valor:** o formato foi desenhado para baratear a **gravação** em lote, não a escrita. Escrever
adiante produz rascunho parcial: na sessão do segundo roteiro, um `IND-F3-03-MARGEM-BRUTA` aberto
"em série" ficou sem checklist e sem notas de edição, e com o texto corrido atrás da tabela — foi
apagado. E a escrita de cada roteiro é onde os achados aparecem (exemplo em disputa com outro vídeo
da mesma onda, arte reutilizável, número que sobe sem que ninguém tenha decidido). Esses achados
mudam o roteiro seguinte, então ele tem que vir depois do anterior estar escrito.

**Não fazer:** entregar pasta incompleta porque "o próximo vídeo vem na mesma leva"; nem deixar um
roteiro meio-escrito no repositório — alguém vai ler aquilo como pronto.

---

### Comparar dois negócios com o mesmo ponto de partida, nunca o mesmo negócio em dois anos

**Prática:** no bloco de exemplo, os dois casos são **dois negócios diferentes** com a mesma máquina
ou cozinha, o mesmo capital, a mesma venda e os mesmos custos de operar. Muda só a **gestão**. A
mudança de preço de mercado (commodity, fornecedor, concorrente que chega) sai do exemplo e vai ao
bloco "quando engana", falada como mercado.

**Valor:** foi a correção do Ivan em 11/12/2026 sobre os dois primeiros roteiros. Comparar a mesma
dona em dois anos troca a variável: o indicador passa a medir **calendário**, e o espectador atribui
ao indicador uma coisa que o mercado fez. Separando os blocos — bloco 5 compara gestão, bloco 7 compara
sorte de preço — cada um mede uma coisa só, que é o que o vídeo afirma medir. Também é o que torna o
caso desfavorável justo: ele continua sendo um negócio real, não um bode expiatório.

**Não fazer:** escrever "no ano seguinte o ingrediente subiu" dentro do bloco de exemplo; nem comparar
negócios de escala ou estrutura de custo diferentes (o caso caro contra o caso barato). Registro e
regra em `marketing/producao/recursos/BANCO_EXEMPLOS_MICRONEGOCIOS.md` §4.

---

### O indicador mede o retorno, não o motivo

**Prática:** todo bloco de exemplo fecha dizendo que o número **não vem com explicação**, e que o caso
desfavorável admite **duas leituras legítimas**: um ano ruim (o ambiente) ou donos ainda aprendendo o
negócio e pagando caro por esse aprendizado. O vídeo diz isso em vez de fingir que distingue, e escolhe
o motivo que **pode ser verdade** para o caso ruim — nunca um motivo inventado como certo. Cartela
recorrente: `MEDE O RETORNO · NÃO O MOTIVO` / `MEDE A FATIA · NÃO O MOTIVO`.

**Valor:** protege as duas linhas invioláveis ao mesmo tempo — não apontar oportunidade (nenhum dos
lados recebe juízo na tela) e não desqualificar pessoa (descreve-se **método de compra**, nunca caráter).
Sem a frase, o espectador lê 5% como "negócio ruim" e 35% como "negócio bom", que é exatamente a
recomendação disfarçada que a série não pode fazer.

**Não fazer:** escrever o caso ruim como erro de caráter, nem fechar o bloco com uma explicação única
do porquê.

---

### O grupo de comparação não entra na fala — a régua diz só "abaixo / mediana / acima"

> **Reversão de 12/12/2026 (D35).** Esta prática já foi escrita ao contrário — "definir pares no
> próprio bloco" — e funcionava enquanto o critério de comparação era tratado como conteúdo de vídeo.
> Ele não é.

**Prática:** no bloco 6, dizer apenas que **você escolhe o indicador** e **aparece a lista de ativos
ranqueada por ele**, e que cada ativo fica **abaixo da mediana, na mediana ou acima**. Não nomear o
grupo: nem "pares", nem "o setor", nem "a média do mercado", nem "todos os ativos do Brasil", nem a
cadeia bolsa→tipo→indústria→setor — em fala ou em cartela. Concorrente continua aparecendo só como
**causa** de mudança de custo ou de preço, nunca como grupo de comparação.

**Valor:** o critério de comparação é uma das coisas que o Veredito faz **depois** de medir o
indicador — é especificação funcional do produto. Um vídeo de 5 min que o explica entrega o método
para sempre, sem login, indexável no YouTube. E o espectador não precisa dele para entender o
indicador: precisa entender o que o número mede e quando engana. A régua de posição ensina a ler sem
entregar o critério, e a dúvida ("contra o quê?") é respondida no app, no bloco 9.

**Não fazer:** dizer "seus concorrentes", "o setor", "a média do mercado" ou "todos os ativos do
Brasil" como grupo de comparação; e **não reaproveitar a cartela `PARES ≠ CONCORRENTES`** — se ela
voltar num roteiro novo é **regressão** (quem leu documentação antiga), não retomada. Fonte da regra:
`DECISOES.md` D35 e `SERIE_INDICADORES.md` §6.1.

---

## Documentação

### Contagem de catálogo se confere contra o código, por script

**Prática:** quando um documento conta itens de um catálogo que o código define (quantos
indicadores por plano, quantos por família), a contagem é validada por script que lê as duas
fontes e compara célula por célula — não por `grep` visual. **A onda segue o código:** o
assinante decide pelo que a tela libera.

**Valor:** as ondas do backlog estavam escritas 17/29/20 a partir dos verbetes do guia; o
`plano.py` libera **17/28/21**. A divergência é um único indicador (CAGR de 3 anos, P23), e o
script mostrou que o outlier é o **verbete**, não a ficha rápida. Sem a checagem automatizada,
66 roteiros sairiam com plano errado na ficha.

**Não fazer:** concluir contagem por soma manual em documento grande, nem "corrigir" o código
para bater com o documento quando o documento é o espelho.

---

### Doc de plano antigo recebe nota, não reescrita

**Prática:** documento que registrou decisão superada ganha no topo
"**Desatualizada (AAAA-MM):** <o que mudou e onde está a versão atual>". O corpo fica
como registro do que se pensava na época.

**Valor:** nota de uma linha diz ao leitor que aquilo é histórico. Reescrever apagaria
a trilha de por que a feature entrou; apagar o arquivo deixaria alguém implementá-la de
novo a partir dele.

**Não fazer:** editar doc histórico para parecer que sempre esteve certo.

---

### Doc que instrui se exclui; doc que registra recebe nota

> Complementa a prática acima, decidido em 20/12/2026 (D37). A linha divisória é **o que o arquivo
> é lido para fazer**, não a idade dele.

**Prática:** antes de aposentar um documento, classifique: (a) **registro** — diz o que se pensava
(`DECISOES.md`, `meetings/`, `HISTORICO.md`): ganha nota de desatualização e o corpo fica;
(b) **instrução** — alguém abre e executa (guia de criação do canal, checklist, template): **exclui**
e reescreve o vigente, registando no DECISOES **o destino de cada item** do antigo (o que virou o quê,
o que foi vetado, o que foi conservado).

**Valor:** o guia de criação do canal de jun/2026 tinha nota implícita ("mantido como referência") e
era instrução literal: seis playlists, quatro sem vídeo, e uma ("CASOS REAIS — PETR4/VALE3") vetada
pela linha editorial §2. É o mesmo mecanismo da cartela aposentada que volta por doc antigo — com
custo maior, porque playlist e handle são decisões difíceis de desfazer.

**Não fazer:** manter guia obsoleto "como referência"; nem excluir um doc de instrução sem registrar
para onde foi cada item dele — exclusão sem mapa faz alguém recriar o item a partir da memória.

---

### Publicar é um artefato: `PUBLICACAO.md` por vídeo

**Prática:** quando o vídeo está montado, fecha-se `marketing/VIDEOS/IND-*/PUBLICACAO.md` com: arquivo
de export a publicar (e quais exports de fase anterior **não** publicar), resolução e duração real
conferidas no projeto, timestamps **do corte final** (lidos da legenda, não da tabela nominal de
blocos), título, thumbnail, descrição com a descarga oficial transcrita do produto, tags, legenda,
sessão/playlist do canal, gates antes de publicar e o que medir em 24 h.

**Valor:** ROTEIRO + CHECKLIST + NOTAS_EDICAO cobrem até a montagem. O "publicar" é onde a
conformidade aparece (disclaimer, sem compra/venda, sem promessa) e onde o trabalho já feito se perde
se não estiver num lugar só: no ROE, o vídeo estava montado em 19/12 e os metadados ainda viviam na
cabeça e num roteiro cujo timing nominal (2:00) já não batia com o corte (1:48).

**Não fazer:** publicar a partir dos metadados do roteiro, nem publicar um `.mp4` de pasta de
tratamento sem conferir qual projeto gerou o corte final.

---

### Divergência entre doc e código é achado a reportar

**Prática:** ao mexer num recurso, confira se o doc descreve o que o código faz.
Divergência é reportada ao Ivan na entrega, com as duas leituras; a correção vai para o
lado que a decisão atual determina.

**Valor:** o screener tinha `somente_base` documentado como ativo e o código o mantinha
desligado. Quem lê o doc programa contra o doc.

**Não fazer:** ajustar o doc em silêncio para casar com o código, nem escolher a direção
por suposição.

---

### Decisão registrada nos repositórios que a mudança tocou

**Prática:** decisão que muda o que o produto promete entra em `docs/DECISOES.md` com
número (D31), data, quem decidiu, **por que** e as consequências para o conteúdo. A
sessão entra em `meetings/AAAA-MM-DD_session.md` e no `HISTORICO.md` de **cada**
repositório tocado.

**Valor:** a remoção do B.A.S.E. aconteceu em três repositórios e foi decidida em um.
Sem registro cruzado, o lado de conteúdo perde o motivo — que é justamente o que impede
a feature de voltar.

**Não fazer:** registrar só no repositório onde o código mudou, nem escrever a decisão
sem a tabela de problemas que a justificou.

---

## Método

### Remoção de feature: o conteúdo é uma das camadas

**Prática:** a varredura de remoção (grep de nome técnico, função, constante e **rótulo
dito ao usuário**, nos quatro repositórios) inclui os materiais de conteúdo. No lado do
código, a feature removida deixa teste de guarda. Ver `veredito-api/docs/PRATICAS.md` →
*Remoção de Feature e Contrato* e `veredito-front/docs/PRATICAS.md` → *Remoção de Coluna
de Tabela*.

**Valor:** a remoção do B.A.S.E. tocou entidade, schema, router, ordenação, testes, PRD,
doc de integração **e o guia de rituais de conteúdo**. Quem trabalha em conteúdo só vê a
última camada.

---

### ROE armadilha usa juros de R$ 400 para conta honesta (100%, não 140%)

**Prática:** a comparação de retorno em 100% de ROE mostra o mesmo lucro (`1.000 ÷ 1.000 = 100%`) quando o empreendedor retira todo o lucro. O juro de **R$ 400** é colocado na fala para mostrar que o empréstimo reduz o lucro líquido (de R$ 1.400 para R$ 1.000) e justamente **aumenta** o ROE de 140% para 100%. Cartela: "este é o cálculo honesto, não o que mostra a tela".

**Valor:** protege a integridade do conteúdo mostrando o efeito do endividamento na métrica. O número `1.000 ÷ 1.000 = 100%` é o retorno real do empreendedor; o `140%` da tela do ROE antigo era o valor a ganhar se o empréstimo **não existisse**, o que não é o caso.

**Não fazer:** omitir o juros e deixar o espectador ver apenas o número "enganoso" sem explicação.

---

### Corte de 1:55 segue regras por bloco: B2 e B6 cortam, B8 vira cartela, B9 não promete próximo vídeo

**Prática:** o corte de 1:55 é calculado removendo falas que podem virar cartelas (lettering). B2 corta porque "A ESCOLHA DEFINE AS PRIORIDADES" é cartela; B6 sai do corte do 2 min (regra da série: régua funde no exemplo); B8 (10s) vira uma cartela fixa; B9 entra no corte só com os nomes dos complementares.

**Valor:** o corte final dura **1:55**, não o tempo nominal da soma dos blocos. A regra permite calcular o corte antecipadamente ao escrever.

**Não fazer:** cortar bloco 5, 7 ou 9 porque "dão mais tempo" - esses blocos são essenciais e permanecem no corte.

---

### Dividend_cagr_5a → Plano Avançado (não Completo)

**Prática:** `dividend_cagr_5a` foi elevado de COMPLETO para PROFISSIONAL (hoje **AVANCADO** — o nome do degrau mudou em 20/12/2026, ver `docs/renomeacao-plano-avancado.md`). O mesmo vale para `dividend_momentum`, `crescimento_lucro`, `liq_sca`, e todos os indicadores de crescimento/dividendo. O CAGR 3 anos continua em COMPLETO.

**Valor:** alinha o backend com as premissas do negócio: o CAGR de 5 anos é um filtro de qualidade de dividendos, e não um indicador de "classe A" para análise de valuations. A diferença entre 3 e 5 anos é de **horizonte temporal**, não de complexidade técnica.

**Não fazer:** colocar CAGR 5a no Básico ou Completo - o Avançado tem o conjunto completo de análise fundamentalista de dividendos.

---

## Produção de vídeo (roteiro, overlays, carrossel)

### A tabela de Timing copia os números do tool, inclusive os feios

**Prática:** as colunas **Derivado** e **ppm** da tabela são a saída do
`count_indicator_words.py` (`derivado = arredonda(palavras ÷ 120 ppm ÷ 5 s) × 5`;
`ppm = palavras ÷ derivado × 60`), nunca uma conta manual por slot. **Tela sem voz** =
slot − derivado; quando dá negativo, escrever o overflow explícito (`−5 s (overflow)`) e
deixar na tabela. Flag de bloco acima de 130 ppm em slot curto (15–20 s) é **artifact do
arredondamento de 5 s**, não fala comprida: o que vale é o total na banda e o derivado
caber no slot. Toda linha `**Tempo:** N palavras` do bloco é parte do roteiro e mentiu se
não bate com o tool.

**Valor:** tabela estimada "a olho" sai com 120 ppm em toda linha — parece compliance e a
montagem não fecha. Na reescrita dos 6 roteiros IFR (25/12/2026) as 30 linhas da tabela
foram sincronizadas com o tool, e o overflow honesto do B4 do Connors informou a edição em
vez de escondê-la.

**Não fazer:** "corrigir" flag de bloco mudando contagem ou escondendo overflow; editar
texto dos blocos sem re-rodar o tool antes de declarar a tabela fechada.

---

### Corte 2:00 tem banda de 190–210 palavras — o FORA DA BANDA do tool é ruído esperado

**Prática:** no formato curto de 5 blocos (1 caso que funciona + 1 que engana), a banda
combinada é **190–210 palavras faladas** (≈90–100 s de fala a ~120 ppm, sobrando 20–30 s de
cartela/tela sem voz dentro dos 2:00). A banda "140–180" que o tool imprime para o formato
curto está desatualizada: o flag `FORA DA BANDA` num roteiro de 190–198 não é defeito, e
não se corta conteúdo para satisfazê-lo.

**Valor:** os 6 roteiros IFR (190–198) fecharam dentro da banda real com os dois exemplos
intactos. Sem registrar a banda combinada, a sessão seguinte "conserta" um flag que já foi
julgado e amputa função de bloco.

**Não fazer:** tratar o flag da banda antiga como blocker; nem medir o corte pela banda dos
5:00 (520–640) — são formatos com bandas próprias.

---

### Reescrita com menos casos varre referências, órfãos e docs dependentes na mesma passada

**Prática:** ao reduzir o número de exemplos de um roteiro (2→1), três varreduras fecham o
trabalho: (1) `grep` das referências `overlays/*.png` no ROTEIRO **contra os arquivos em
disco** — deletar só depois de confirmação do usuário, e conferir também o **órfão
inverso** (T2-04 usava `falha-2` e deixava `falha-1` órfã; o slot usado não segue convenção);
(2) docs dependentes da estrutura antiga (CHECKLIST, NOTAS_EDICAO, metadados) são
**sinalizados na entrega**, não reescritos em silêncio; (3) re-contagem pelo tool depois de
cada leva de edição.

**Valor:** 11 overlays viraram órfãos na redução para 1 caso por vídeo; sem a varredura
referência-vs-disco, órfão vira "asset que alguém acha que o roteiro usa". Doc de instrução
descrevendo estrutura antiga é a porta pela qual ela volta (mesmo mecanismo da cartela
aposentada).

**Não fazer:** assumir que o caso ativo é sempre `-1`; apagar órfão sem perguntar; reescrever
CHECKLIST por conta própria enquanto a decisão do formato não está batida.

---

### Texto do carrossel vem do roteiro, block por block; overflow se confere por bbox

**Prática:** o JSON do `gerar_carrossel` preenche `kicker/titulo/subs` lendo o ROTEIRO:
01-gancho = pergunta do B1, 02-ficha = ficha do B2, 03-medicao = faixas/limites do B2,
04-funciona = o caso do B3, 05-falha = o caso do B4, 06-destino = o aviso do B5; as 6
`saidas` da legenda espelham os blocos. O painel de texto **cresce para caber** — a
verificação de overflow é o **bbox da camada alfa do `NN-*-texto.png`** (inferior ≤ 1331
num card de 1350), não inspeção visual card a card.

**Valor:** o carrossel deixa de ser conteúdo novo a escrever e vira a mesma fala em seis
tela — coerente com o vídeo e conferível por script numa passada.

**Não fazer:** inventar texto de card fora dos blocos do roteiro; nem revisar visualmente 36
cards quando o bbox responde a pergunta.

---

### Asset perdido se reconstrói por pixels a partir do irmão de layout, com verificação por bbox

**Prática:** regenerar um overlay cujo crop/script gerador se perdeu (o `generate_falha` da
skill ficou inutilizável) parte do arquivo **irmão que compartilha o layout do card**
(T2-07 `falha-1` foi feita a partir da `falha-1` do T2-06): limpar o retângulo do cartão e a
banda de lettering, redesenhar só o que muda (baseline/spike, limiar, texto), e **verificar
as bboxes da balança e das velas idênticas às da fonte**.

**Valor:** preserva a identidade visual da família quando o gerador não roda; a bbox idêntica
prova que o que mudou foi só o gráfico, não a arte-base.

**Não fazer:** gerar do zero quando existe irmão de layout no repositório — não casa com o
resto da família.

---

### Scripts de produção rodam em Python específico — conferir antes de assumir

**Prática:** `impl.py` (skill `criar-roteiro-video-indicador`, overlays e carrossel) precisa
de Pillow e roda com `D:\Tools\Python314\python.exe` (PIL resolvido de
`C:\Users\iguim\AppData\Local\Temp\opencode\pylibs`); `count_indicator_words.py` roda com o
python do venv do `veredito-api` e recebe **um** `ROTEIRO.md` por chamada, não uma pasta.

**Valor:** o python do venv não tem PIL, e `python`/`python3` no PATH são stubs da MS Store —
a tentativa errada custa os primeiros minutos de toda sessão de geração e parece bug do script.

**Não fazer:** rodar os dois scripts com o mesmo binário, nem passar diretório ao contador.
