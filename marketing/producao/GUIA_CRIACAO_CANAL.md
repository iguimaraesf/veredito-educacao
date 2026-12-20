# GUIA DE CRIAÇÃO DO CANAL — Veredito Invest

**v2.1 — 2026-12-20.** Substitui `GUIA_CRIACAO_CANAL_COMPLETO.md` (v1, 24/06/2026), excluído:
a estrutura de 6 playlists do v1 (SOU OU NÃO SOU / FUNDAMENTOS / COMO USAR / CASOS REAIS /
VIESES / MERCADO) é anterior ao modelo de duas trilhas (D1), à Série dos Indicadores (D32) e ao
formato 2 min (D36). Os roteiros de pessoa (TEA, "por que não vendo curso", perda de R$ 30 mil)
do v1 saem do canal no lançamento: ficam na zona cinzenta da linha editorial (§3) e só entram
se o Ivan escolher. Decisão registrada em `../../docs/DECISOES.md` (D37).

**v2.1 (2026-12-20):** entrada do propósito do canal como funil de aquisição de assinaturas
(§1.1), do princípio "sem jargão técnico" (§1.2), da nota das duas séries de indicadores
(§2.2, §3) e do passo a passo de abertura estendido da arte à publicação (§4.1–§4.5).

Este guia define **o canal**: identidade, sessões (playlists) e o passo a passo de abertura —
inclusive os prompts de geração da arte do canal (§4.1). O **conteúdo** de cada vídeo continua em
`../estrategia/` (`SERIE_INDICADORES.md`, `LINHA_EDITORIAL.md`, `SEO_E_METADADOS.md`) e
`../VIDEOS/`. Em divergência, vale o `estrategia/`.

---

## 1. O que o canal é antes de qualquer configuração

| | |
|---|---|
| Produto | **calculadora** de indicadores técnicos e fundamentalistas de mercado — ferramenta informacional |
| Canal | aquisição (Trilha A): quem nunca ouviu falar do Veredito aprende o indicador |
| Não é | curso (Trilha B, fica no app), recomendação, corretora, gestora, canal de dicas |
| Regra que organiza tudo | o vídeo **ensina**; o **produto** recomenda — e ainda assim só "favorável / desfavorável" (D23, regra inviolável 1) |

O canal não tem "carrossel de playlist" nem playlist-âncora de 20 vídeos. Ele abre com **uma
sessão em produção** e cresce por sessão. Uma playlist vazia no canal poluído é pior que uma
playlist cheia: o visitante lê o catálogo como promessa não cumprida.

### 1.1 Propósito: funil de assinaturas, não de dicas

O canal existe para **aquisitar assinaturas do Veredito Invest** — é o topo do funil
(`../estrategia/FUNIL_CONTEUDO.md`). A mecânica é sempre a mesma, em toda a produção:

1. **Educando primeiro.** O vídeo ensina o indicador: o que ele mede, como se calcula e onde ele
   engana. A pessoa que nunca ouviu falar do Veredito sai do vídeo entendendo o indicador —
   antes de qualquer menção ao produto.
2. **Sinceridade quando a pessoa ainda não está pronta para investir.** Quem está perdendo
   dinheiro, tem meta errada ou tem medo do que não entende ouve uma resposta direta, nunca um
   empurrão: "se a sua meta é exposição ao dólar ou alinhar a carteira a valores seus (M7/M8),
   o app não mede isso hoje — e o vídeo diz isso em vez de prometer"
   (`SERIE_INDICADORES.md` §5: M7 e M8 ficam sem vídeo de propósito, porque fabricar
   conteúdo seria prometer o que o app não faz). O canal não vende a quem não está
   pronto; ele diz que não está pronto, e mostra onde o produto entra quando estiver.
3. **A conversão é produto, nunca canal.** O link do app (com UTM, `FUNIL_CONTEUDO.md`
   estágio 3) está na descrição; a menção em voz alta é **uma** vez por vídeo, no bloco 9
   (regra permanente 5). O canal não tem checkout: tem assinatura do produto.

### 1.2 Sem jargão técnico — princípio, não estilo

A série existe para **simplificar o complexo, não exibir domínio** (`SERIE_INDICADORES.md` §6.2):

- fórmula **na tela**, tradução **na fala** — o espectador nunca é obrigado a ler contabilidade;
- todo termo técnico do nome do indicador é definido em uma linha de fala, em linguagem comum
  (ex.: "patrimônio líquido é quanto os donos colocaram, mais o lucro que foi ficando lá
  dentro");
- nenhum termo do mecanismo do produto vaza para a fala — a lista canônica está em
  `SERIE_INDICADORES.md` §6.1 (convicção, direção, pares, camada macro…).
- O mesmo vale para toda a identidade deste guia: descrição, banner, thumbnail e fala sem
  jargão — a arte anuncia *clareza*, não *especialidade*.

---

## 2. Identidade do canal

### 2.1 Nome e handle

- **Nome de exibição:** `Veredito Invest`
- **Handle:** `@vereditoinvest` (conferir disponibilidade; se ocupado, `@veredito.invest`). O
  handle é o nome que vai em link de vídeo, thumbnail de rede social e na tela do app — decidir
  uma vez, antes de publicar qualquer vídeo.

### 2.2 Descrição do canal (aba "Sobre")

```
Indicadores explicados pela conta, sem jargão e sem promessa. Um vídeo por indicador: o que ele mede, como se calcula e onde ele engana.

O Veredito Invest é uma ferramenta informacional, uma calculadora de indicadores técnicos e fundamentalistas de mercado. Não constitui recomendação de investimento nem aconselhamento financeiro.
```

> O **último parágrafo** ("O Veredito Invest é uma ferramenta informacional…") **é transcrição**
> de `DEFINICAO_OFICIAL` + `DESCARGA_OFICIAL`
> (`veredito-front/src/lib/produto/definicaoOficial.ts`). Não reescrever à mão: copiar de lá. É a
> mesma frase das telas do app, dos Termos e da página de metodologia — divergir aqui é
> inconsistência de discurso sobre o enquadramento regulatório, não erro de layout. O parágrafo
> primeiro ("Indicadores explicados pela conta…") é copy do canal, não da definição oficial: pode
> mudar, mas só junto com este guia.

> "Um vídeo por indicador" vale para as **duas séries do canal hoje**: fundamentalistas
> (`Escolha de Carteira — fundamentalistas`, §3.1) e técnicas (`Reversão e Momento —
> indicadores técnicos`, §3.2). O canal cresce por sessão (§1); a frase se estende a cada
> série que abrir, sem reescrever a descrição.

### 2.3 Logo (ícone do canal)

Monograma **V** cujo traço direito é uma seta para cima:

```
Bold geometric monogram letter "V": the right stroke doubles as an upward arrow,
deep blue body (#2563eb) with gold tip accent (#D4AF37),
flat vector art, no shading, no gradients, minimalist app-icon style,
favicon-ready, works at 16x16 size, single recognizable shape,
high contrast, white background, no text, centered composition,
rounded square container, modern fintech branding
```

Tamanhos: **800×800** (YouTube) · 256×256 (favicon) · 1024×1024 (outras redes). O mesmo arquivo
serve app e canal — a marca é uma só.

### 2.4 Banner (2560×1440; área de segurança 1546×423)

```
Abstract fintech banner for YouTube channel header:
deep blue (#2563eb) background with geometric gradient to white,
centered upward-pointing arrow in gold (#D4AF37),
minimalist design showing clarity and growth,
flat vector art, no gradients,
text area reserved on left side for channel name,
professional corporate aesthetic, modern investment app branding,
no human figures, high contrast, 2560x1440
```

O banner **não promete resultado**: seta = clareza/leitura, não valorização. Sem número, sem
gráfico de alta, sem "renda passiva". Texto "Educacional · Sem recomendação" na faixa de
segurança central, legível no mobile.

### 2.5 Paleta e tipografia

| Elemento | Cor | Código |
|---|---|---|
| Primária | Azul profundo | `#2563eb` |
| Destaque | Ouro | `#D4AF37` |
| Fundo | Branco | `#FFFFFF` |
| Texto | Cinza escuro | `#333333` |
| Separador | Cinza claro | `#F5F5F5` |

**Títulos:** Montserrat Bold · **Corpo:** Open Sans · **Números/dados e lettering:** IBM Plex Mono
(Google Fonts, grátis). Mesma paleta e as mesmas fontes dos letterings da série
(`../estrategia/PROMPT_BASE_NIGHTCAFE.md`) — o lettering do vídeo e o banner têm de parecer o
mesmo objeto.

---

## 3. Sessões (playlists)

> **"Sessão" é o nome do canal para playlist**: um conjunto de vídeos com a mesma função, o mesmo
> formato e entrada independente. É o que o visitante vê no canal e o que o app aponta.
>
> O canal tem **duas séries hoje** — as de indicadores: fundamentalistas (§3.1, em produção) e
> técnicas (§3.2, planejada). Ambas seguem a regra do canal, "um vídeo por indicador"; a terceira
> sessão (vieses, §3.3) só abre depois das duas em produção.

### 3.1 Sessão ativa — criar hoje

#### `Escolha de Carteira — fundamentalistas`

| | |
|---|---|
| Função | ensinar **o quê** medir: a pessoa escolhe os indicadores que combinam com a meta dela |
| Conteúdo | Série dos Indicadores — onda 1 (17 vídeos do plano **Básico**), depois ondas 2 (Profissional) e 3 (Completo) |
| Formato | 2 min vertical, ritual de 5 blocos (B1 gancho · B2 ficha · B3 exemplo · B4 o que não mostra · B5 aviso), silêncio de 2-3 s após cada número (D36) |
| Entrada | livre — cada vídeo se basta; o link do app leva pelo indicador, não pela ordem |
| Ordem na playlist | **por família** (Rentabilidade, Valuation, Dividendos, Endividamento e Solvência, Liquidez e Negociação, Caixa e Investimento, Tributos e Retenção, FII — Portfólio, Notas Compostas). A **publicação** intercala família para a sessão não virar lista exaustiva de margens |
| Nome dos vídeos | `[Nome do indicador no app]: [o que ele responde]` — `ROE: quanto o seu dinheiro rendeu dentro do negócio` |
| Thumbnail | um layout por família (9 layouts), nome do indicador ao centro. **Não** fazer 66 artes únicas |

Um vídeo por indicador entra na sessão (a família é a ordem interna, acima); a sessão é a
maratona de quem quer montar a própria seleção do zero.

**Sessão × "playlist por família"** (D32 falava de playlist por família; agora a unidade do canal
é a sessão): a sessão é o que o canal mostra e o que o app aponta. A família passa a ser a
**ordem interna** da sessão. Quando a sessão passar de ~15 vídeos publicados, abre-se a
sub-playlist por família (`Escolha de Carteira · Rentabilidade`, …) e a sessão-mãe passa a listar
as sub-playlists — decisão a tomar na prática, com número, e registrar em `docs/DECISOES.md`.
Enquanto a onda 1 tem 2 vídeos, criar 9 playlists vazias não serve a nada.

### 3.2 Sessão planejada — criar só quando houver 1 vídeo editado

#### `Reversão e Momento — indicadores técnicos`

| | |
|---|---|
| Função | ensinar **quando**: os indicadores técnicos que disciplinam entrada e saída no que a pessoa já escolheu (meta M6) |
| Conteúdo | famílias técnicas do app: **Tendência** (MACD, médias, ADX, Supertrend, Ichimoku…), **Osciladores e Momentum** (RSI e variações, estocástico, Williams %R, CCI), **Volatilidade** (Bollinger, ATR, Keltner), **Volume** (OBV, VWAP, MFI, acumulação/distribuição), **Estrutura de Preço (Renko)**, **Sentimento** |
| Formato | o mesmo ritual de 5 blocos, 2 min — a previsibilidade é da série, não da família |
| Limite editorial | a tela **Simulação** pode ser mostrada como "como essa escolha teria se comportado nos últimos 5 anos"; **nunca** "testei este indicador" nem "este indicador acertou" — o extrato é hipotético (`SERIE_INDICADORES.md` §3) |
| Status | `[A CONFIRMAR]` — nome e corte das famílias decidem-se depois dos 5 primeiros vídeos da onda 1 publicados. Registrar a decisão em `docs/DECISOES.md` |

⚠️ O fundamentalista decide *o quê*; o técnico decide *quando*. As duas sessões não se misturam
dentro do mesmo vídeo, e um vídeo técnico não se apropria do mecanismo do fundamentalista.

### 3.3 O que o v1 previa e **não** entra no canal agora

| Playlist do v1 | Destino no modelo atual |
|---|---|
| SOU OU NÃO SOU (credibilidade) | vira **um vídeo** "quem é o Veredito Invest", fora de sessão, só quando houver massa crítica. Roteiros de pessoa (TEA, "não vendo curso") ficam na zona cinzenta (`LINHA_EDITORIAL.md` §3) |
| FUNDAMENTOS | absorvido pela sessão de fundamentalistas — explicar o indicador **é** o fundamento |
| COMO USAR VEREDITO | Trilha B (curso do app, `plano-de-aulas/`). Se um tutorial de tela entrar no canal, é vídeo fora de sessão, nunca dentro das sessões da série |
| CASOS REAIS (PETR4, VALE3) | **não entra**: análise de ativo real como oportunidade é vetada (`LINHA_EDITORIAL.md` §2) |
| VIESES E ERROS | candidata a sessão futura, `[A CONFIRMAR]`, depois das duas sessões de indicadores estarem em produção |
| MERCADO FINANCEIRO | entra só como leitura de mecanismo, nunca previsão de preço (`LINHA_EDITORIAL.md` §3) |

---

## 4. Passo a passo de abertura do canal

A ordem importa: arte antes da conta (o upload é dia 0, não uma surpresa), conta antes da
sessão (não existe playlist sem canal), e a sessão antes do primeiro vídeo publicado.

### 4.1 Arte do canal (antes de abrir a conta)

| Peça | Prompt / fonte | Saída |
|---|---|---|
| Logo (ícone do canal) | §2.3 (prompt inline) | 800×800 (YouTube) · 256×256 (favicon) · 1024×1024 (outras redes) |
| Banner | §2.4 (prompt inline) | 2560×1440; conferir a área de segurança 1546×423 no editor antes de subir |
| Layouts de thumbnail das famílias | base em `../estrategia/PROMPT_BASE_NIGHTCAFE.md` + **um layout por família** (9 para a sessão fundamentalista, depois as famílias técnicas quando §3.2 abrir): nome do indicador ao centro, paleta azul `#2563eb` + ouro `#D4AF37` (`SERIE_INDICADORES.md` §8) | um layout por família — **não** 66 artes únicas |

O prompt base da NightCafe vale para os layouts de thumbnail:

```
minimalist flat cartoon illustration, thick uniform navy outlines (#1F2A37), flat solid
fills, no gradients, no texture, single flat offset shadow, limited palette of five colors
max (off-white #F5F3EE, navy #1F2A37, gold #D4AF37, blue #2563EB, warm grey #D8D5CE),
simple geometric shapes with rounded corners, one clear focal object, generous empty
space, centered composition, 4:5 portrait, no text.
```

Regras da arte (repetir do `PROMPT_BASE_NIGHTCAFE.md`, porque é aqui que ela vira arquivo):

1. **Nunca** texto na arte gerada: o nome do indicador entra **na edição**, por cima do layout
   da família. É por isso que o canal tem 9 layouts (um por família), não 66 artes únicas
   (`SEO_E_METADADOS.md` §5: até ~15 caracteres, complementa o título — não o repete).
2. **Nunca** rosto humano identificável.
3. **Sempre** a paleta de 5 cores — cor nova sai na edição, não entra no prompt.
4. A arte do canal (logo, banner) e a arte dos vídeos (thumbnails) seguem a mesma marca:
   o lettering do vídeo e o banner têm de parecer o mesmo objeto (§2.5).

**Checklist 4.1**

- [ ] Logo em 800×800 · 256×256 · 1024×1024 — teste no tamanho de favicon antes de aprovar
- [ ] Banner em 2560×1440 com a faixa de segurança 1546×423 conferida (o texto da faixa
      sobrepõe o nome do canal em desktop, tablet e mobile)
- [ ] 9 layouts de família gerados e guardados em `../VIDEOS/` (um por família; quando §3.2
      abrir, os das famílias técnicas entram no mesmo padrão)
- [ ] O mesmo arquivo de logo serve app e canal — não criar variação de canal (§2.3)

### 4.2 Dia 0 — conta

1. Criar o canal com a conta Google do produto (não a pessoal). Verificação por telefone para
   liberar vídeo > 15 min, thumbnail customizada e (para Shorts) a capa custom (`PUBLICACAO.md`
   do ROE: sem verificação, Short só aparece com quadro sugerido).
2. Upload de logo (800×800) e banner. Preencher "Sobre" com o texto do §2.2 (com a descarga
   oficial). Link do site: `vereditoinvest.com.br` (ou o domínio vigente conferido em
   `produto/PRD.md`).
3. Handle escolhido e reservado também nas outras redes.
4. Configuração da página: aba "Vídeos" ativa · nenhuma aba de playlist vazia.

### 4.3 Dia 0 — sessões

5. Criar a playlist **`Escolha de Carteira — fundamentalistas`** com descrição de uma linha:
   "Um indicador por vídeo: o que mede, a conta, e onde ele engana." Adicionar o primeiro vídeo
   no momento da publicação.
6. Não criar `Reversão e Momento` antes de existir o primeiro vídeo técnico editado.
7. Sessões futuras (vieses, "quem é o Veredito") só com conteúdo editado — §3.2/§3.3; a
   decisão de abrir entra no `../../docs/DECISOES.md`.

### 4.4 Publicação (o primeiro é o ROE)

8. Seguir `../VIDEOS/IND-F3-01-ROE/PUBLICACAO.md` — metadados, legenda, gates, e o registro no
   `BACKLOG_INDICADORES.md`.
9. Cadência anunciada e cumprida: **terça e quinta, 18h** (`FUNIL_CONTEUDO.md`). Publicação é
   melhor que maratona inicial: o algoritmo testa vídeo por vídeo, e a série tem 66.

### 4.5 Depois de 24 h

10. Medir: retenção aos 30 s, retenção no bloco do exemplo, vídeos por sessão na playlist
    (`KPIS.md`). Registrar no `BACKLOG_INDICADORES.md`. **Nunca** medir lucro/retorno de quem
    assistiu (regra inviolável 9).
11. Se a sessão passar de ~15 vídeos publicados: abrir sub-playlists por família
    (`Escolha de Carteira · Rentabilidade`, …) e registrar a decisão no `DECISOES.md` (§3.1).

---

## 5. Regras permanentes do canal (não negociáveis)

1. **Favorável / desfavorável**, nunca compra/venda — título, fala, thumbnail, descrição,
   comentário fixado.
2. Disclaimer de não-recomendação em **toda** descrição + cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO`
   em todo vídeo.
3. Nenhuma promessa de retorno, previsão de preço, carteira recomendada, ativo como oportunidade.
4. Nenhum clickbait, urgência artificial, inimigo fabricado. Criticar a técnica, nunca a pessoa.
5. Menção ao app no máximo **uma vez** por vídeo, como onde ver o sinal — não como oferta.
6. Nenhum dito em vídeo que explique **como o app transforma o indicador em decisão**
   (convicção, direção, pares, camada macro) — lista canônica em `SERIE_INDICADORES.md` §6.1.
7. Nenhum preço dito em voz alta. Dizer o **plano** da ficha (Básico / Profissional / Completo) é
   fronteira do vídeo com o produto, não oferta.
8. Não desqualificar consultor financeiro (conformidade CADE).
9. Métricas medem compreensão e uso, nunca o lucro do usuário.
10. Teste das 4 perguntas (`LINHA_EDITORIAL.md` §5) antes de publicar. Sempre.

---

## 6. O que este guia não faz

- **Não escreve roteiro.** Roteiro é `../VIDEOS/{CODIGO}/ROTEIRO.md` (skill `roteiro-video`).
- **Não define metadados por vídeo.** Título/descrição/tags/thumbnail: `../estrategia/SEO_E_METADADOS.md`
  e skill `metadados-youtube`.
- **Não substitui o plano da série.** Ondas, nomenclatura, ritual e termos proibidos:
  `../estrategia/SERIE_INDICADORES.md`.
- **Não é o curso.** Trilha B: `../plano-de-aulas/`.
