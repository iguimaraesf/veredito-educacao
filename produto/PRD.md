# PRD — Veredito Invest

Product Requirements Document. Define **o que** o produto é, **para quem**, **quais
funcionalidades** entrega e **quais regras de negócio** governam seu comportamento.

> Para arquitetura técnica, stack, padrões de código e instruções de implementação,
> ver `CLAUDE.md` na raiz do projeto. Este documento é a fonte da verdade de **produto**;
> o `CLAUDE.md` é a fonte da verdade de **engenharia**.

---

## 1. Visão Geral do Produto

**Veredito Invest** é uma plataforma de análise de ativos financeiros de caráter
**exclusivamente informacional**. Calcula indicadores técnicos e fundamentalistas e
apresenta o resultado como um veredito consolidado de oportunidade de compra ou venda.

Operado pela **Inavan Serviços**, com sede em Guarulhos/SP.
Contato legal: `legal@vereditoinvest.com.br`.

### 1.1 O que o produto É

- Uma ferramenta de leitura e interpretação de indicadores técnicos e fundamentalistas.
- Um "tradutor" de sinais de mercado em um veredito descritivo: **ALERTA FORTE FAVORÁVEL**,
  **ALERTA FAVORÁVEL**, **AGUARDAR**, **ALERTA DESFAVORÁVEL** ou **ALERTA FORTE DESFAVORÁVEL**.
  Nenhum rótulo é verbo de ordem — o app informa convergência, não manda comprar ou vender.
- Uma camada de transparência: todo cálculo (score, totais de carteira, ganho/perda) é
  exibido de forma explícita, nunca apenas o resultado final.

### 1.2 O que o produto NÃO é

- **Não é** corretora, gestora de recursos, analista de valores mobiliários nem
  consultora de investimentos.
- Todo sinal é **informacional** — **nunca constitui recomendação de investimento**.
- Não executa ordens, não custodia ativos, não acessa contas de corretora do usuário.

### 1.3 Princípio central

> O Veredito Invest é uma ferramenta informacional, uma calculadora de indicadores técnicos e
> fundamentalistas de mercado. Não constitui recomendação de investimento nem aconselhamento
> financeiro. Abra operações na sua corretora.

Este texto é obrigatório, **exatamente como está**, em toda tela de análise (componente
`<Disclaimer />`). As três frases vêm de `src/lib/produto/definicaoOficial.ts` e são as mesmas
em `/onboarding`, `/terms` e `/metodologia`.

---

## 2. Objetivos do Produto

1. Ajudar o investidor pessoa física da B3 a interpretar indicadores técnicos e
   fundamentalistas sem precisar dominá-los tecnicamente.
2. Reduzir o tempo de decisão entregando um veredito consolidado por ativo, em vez de
   múltiplos números desconectados.
3. Construir confiança através de transparência radical: mostrar o cálculo (ex:
   "10 ações × R$ 30,00 = R$ 300,00"), nunca apenas o resultado.
4. Sustentar o produto via assinatura em camadas (Básico → Profissional → Completo),
   cada nível liberando mais mercados, indicadores e inteligência artificial.
5. Expandir progressivamente a cobertura de mercados: B3 hoje; Nasdaq, Europa, Japão e
   criptomoedas nos planos superiores.

---

## 3. Persona

**Investidor pessoa física da B3, 25–45 anos.**

- Já tem conta em corretora e já opera, mas não domina indicadores técnicos/fundamentalistas.
- Não é day trader profissional — não quer (nem precisa) acompanhar o mercado o dia todo.
- Quer confiança para decidir, não jargão técnico.

**Tom de voz**: analista sênior que você gostaria de ter como amigo — direto, honesto,
acessível, calmo. Nunca alarmista, nunca "vendedor".

---

## 4. Funcionalidades (Features)

### 4.1 Autenticação e Conta

| Funcionalidade | Descrição |
|---|---|
| Registro | Cadastro com aceite de termos. E-mail de boas-vindas com link de confirmação (não recebe o e-mail padrão do Supabase — apenas um e-mail, da Veredito). |
| Login | Autenticação por e-mail/senha. Detecta conta inativa (soft delete) e oferece reativação. |
| Logout | Encerra sessão. |
| Edição de perfil | Usuário edita nome completo. E-mail é somente leitura. |
| Exclusão de conta (soft delete) | Usuário confirma com e-mail, senha e o texto "CONFIRMO". Conta marcada como inativa; período de carência de **30 dias**; reativa fazendo login novamente; após 30 dias, exclusão permanente. |
| Reativação de conta | Login durante o período de carência limpa o estado de inativação automaticamente. |
| Alteração/recuperação de senha | Usuário solicita por e-mail; recebe link de redefinição; define nova senha. Resposta sempre genérica (não revela se o e-mail existe, por segurança). |

```mermaid
sequenceDiagram
    participant U as Usuário
    participant FE as Front-end
    participant API as API de login
    participant SB as Autenticação

    U->>FE: informa email/senha
    FE->>API: login
    API->>SB: valida credenciais
    SB-->>API: sessão (ou erro)
    API->>API: verifica se a conta está inativa
    alt conta inativa (soft delete)
        API-->>FE: solicita reativação
        FE->>U: oferece reativar conta
    else conta ativa
        API-->>FE: sucesso
        FE->>U: acessa o Dashboard
    end
```

### 4.2 Carteira (Portfólio)

O usuário monta uma carteira de ativos da B3 e acompanha, por ativo:

- **Total médio investido**: quantidade de ações × preço médio de compra.
- **Total atual de mercado**: quantidade de ações × preço atual (preço de sinal do
  indicador técnico mais recente). Enquanto o preço atual não está disponível, o sistema
  usa o preço médio como valor provisório — **sem exibir erro**.
- **Ganho ou perda**, em reais e em percentual sobre o total médio investido:

$$
\text{Percentual} = \frac{\text{Total atual} - \text{Total médio}}{\text{Total médio}} \times 100
$$

Exibido em **azul** quando é ganho (ou zero) e em **vermelho** quando é perda — nunca em
verde, para não confundir com a paleta de "COMPRA". Cada item da carteira mostra essa conta
de forma explícita, em uma única linha: `N ações × PM = R$ total médio | N ações × preço
atual = R$ total atual | Ganho/Perda: ±R$ valor (±X,XX%)`. O resumo no topo da tela soma
os totais de toda a carteira e mostra a mesma diferença, com a mesma convenção de cor.

**Gestão de ativos na carteira:**

| Ação | Regras |
|---|---|
| Adicionar ativo | Informa ticker, quantidade e preço médio. Quantidade e preço médio podem ser `0` ao mesmo tempo (posição ainda sem registro). Havendo ações (`quantidade > 0`), o preço médio não pode ser `0`. Negativos são proibidos em ambos os campos. |
| Editar ativo | Pode alterar ticker, quantidade e preço médio de um item já existente. Mesmas validações do item anterior. |
| Remover ativo | Remove a posição da carteira. |

**Regra de negócio crítica — ticker duplicado na edição**: não é permitido editar um item
trocando o ticker para um que **já existe em outro item** da carteira do mesmo usuário.
Exemplo: o usuário tem PETR4 e ITUB4; editar ITUB4 trocando o ticker para PETR4 deve ser
bloqueado, com mensagem de erro — caso contrário, PETR4 apareceria duplicado na lista.
Editar um item mantendo o mesmo ticker (alterando só quantidade/preço médio) é sempre
permitido.

### 4.3 Análise de Ativos — Veredito

Cada ativo recebe um veredito consolidado, calculado a partir do **consenso ponderado
por convicção** dos indicadores **técnicos** (o score fundamentalista é exibido em
paralelo, como referência e apoio à decisão, mas não entra no cálculo do veredito):

```
consenso = soma(direcao × conviccao) / soma(conviccao)
```

Cada indicador pesa proporcionalmente à sua `conviccao` (0.0 a 1.0) — um indicador com
alta convicção influencia mais o consenso final do que um com baixa convicção, em vez de
todos os indicadores valerem o mesmo peso (média simples). Se a soma das convicções for
zero (nenhum indicador com convicção atribuída), o consenso é definido como `0`
(neutro), por convenção explícita — nunca uma divisão por zero. Implementado em
`calcularScoreMedio` (`src/lib/analise/veredito.ts`), reaproveitado por `/portfolio`,
`/analise` e `/onboarding`.

> **Nomenclatura**: o conceito chamado `confianca` no contrato JSON do back-end Python
> (API externa) é chamado de **convicção** no domínio do front-end (`Sinal.conviccao`,
> coluna `sinais.conviccao`) — ver `CLAUDE.md`, seção 7.2.

```mermaid
flowchart TD
    S[Sinais técnicos do ativo] --> CM[Consenso ponderado por convicção]
    CM --> SCORE{Score}
    SCORE -->|indicador fora do plano| IGNORA[Indicador ignorado no cálculo]
    SCORE --> NEUTRO{Score entre -20 e +20?}
    NEUTRO -->|sim| AGUARDAR[Badge AGUARDAR<br/>oculta o sinal composto]
    NEUTRO -->|não| VARIANTE[Classifica variante]
    VARIANTE --> BADGE[ALERTA FAVORÁVEL / ALERTA FORTE FAVORÁVEL /<br/>ALERTA DESFAVORÁVEL / ALERTA FORTE DESFAVORÁVEL]
```

- Quando o score cai na faixa neutra (-20 a +20), o sistema exibe apenas o badge
  "AGUARDAR" em amarelo — não força um veredito direcional artificial.
- Indicadores fora do plano do usuário aparecem com um ícone de cadeado, em vez do score,
  sinalizando que aquele dado é exclusivo de planos superiores.
- A tela "Análise" lista, sem parâmetro, todos os ativos da carteira com seu veredito;
  com um ticker selecionado, mostra o detalhe daquele ativo.
- Falhas ao calcular a análise de um ativo (indisponibilidade do provedor de dados) são
  comunicadas ao usuário com uma mensagem de erro amigável — a tela nunca fica presa
  silenciosamente em "AGUARDAR" com dados zerados sem explicação.

### 4.4 Dashboard

A tela inicial ("Vereditos de hoje") mostra, para cada ativo da carteira do usuário, seu
veredito do dia. Carteira vazia exibe estado vazio explícito ("Nenhum sinal disponível
hoje") — nunca dados de exemplo.

### 4.5 Onboarding (vitrine pública)

Página pública (sem necessidade de login) que demonstra o produto usando PETR4 como
exemplo real — nunca números fixos/inventados. Enquanto o exemplo carrega, ou se a busca
falhar, a tela mostra apenas um estado de carregamento, nunca um valor fictício.

### 4.6 Planos e Assinaturas

#### Planos disponíveis

| Plano | Mensal | Anual | Resumo |
|---|---|---|---|
| 🔵 Básico | R$ 49,90 | R$ 499 (2 meses grátis) | Todos os ativos da B3, 16 indicadores técnicos + 20 fundamentalistas de 1ª passada (P/L, P/VP, ROE, ROIC, Margens, Dívida, DY, Beta, Liquidez) |
| 🟣 Profissional ⭐ Mais Popular | R$ 79,90 | R$ 799 (2 meses grátis) | Tudo do Básico + Nasdaq + indicadores avançados: Crescimento (Receita, EBITDA, Lucro), Valuation (EV/EBITDA, EV/Receita, FCF Yield, Graham, PEG), Solvência profunda |
| 🟡 Completo | R$ 89,90 | R$ 899 (2 meses grátis) | Tudo do Profissional + Scores compostos (Futuro, Dividendo, Qualidade), DCF, Sentimento de notícias (LLM), Keltner, ADX, Ichimoku, Vacância FII |

> Os preços exibidos acima são a referência de copy original. **O preço real vem do banco
> de dados em tempo real** — ver decisão técnica em `CLAUDE.md`, seção "Preços dinâmicos".

#### Tabela de recursos por plano

| Recurso | Básico | Profissional | Completo |
|---|:---:|:---:|:---:|
| Termômetro de oportunidade | ✅ | ✅ | ✅ |
| Força da oportunidade | ✅ | ✅ | ✅ |
| Cruzamento de Médias / MACD | ✅ | ✅ | ✅ |
| Motivos da oportunidade | ✅ | ✅ | ✅ |
| Ranking de oportunidades | ✅ | ✅ | ✅ |
| Todos os ativos da B3 | ✅ | ✅ | ✅ |
| Mercado EUA (Nasdaq) | ❌ | ✅ | ✅ |
| Fundamentalistas 1ª passada (P/L, P/VP, ROE, Margens, Dívida, DY, Beta, Liquidez, Payout, Market Cap, Giro) | ✅ | ✅ | ✅ |
| Amplitude Anual | ❌ | ✅ | ✅ |
| Crescimento (Receita, EBITDA, Lucro, Patrimônio, Sustentável) | ❌ | ✅ | ✅ |
| Valuation avançado (EV/EBITDA, EV/Receita, FCF Yield, Graham, PEG Ratio, Cap Rate FII) | ❌ | ✅ | ✅ |
| Solvência profunda (Liquidez Seca, Perfil Financiamento, Altman Z-Score, Liquidez Corrente, Divida/EBITDA) | ❌ | ✅ | ✅ |
| ROIC | ❌ | ❌ | ✅ |
| Scores compostos (Futuro, Dividendo, Qualidade, Saúde Financeira, Valuation) | ❌ | ❌ | ✅ |
| Fluxo de Caixa Descontado (DCF) | ❌ | ❌ | ✅ |
| Sentimento de notícias (LLM) | ❌ | ❌ | ✅ |
| Indicadores técnicos avançados (Keltner, ADX, Ichimoku, Renko, QQE, Fisher, Supertrend, VWAP, CCI, Choppiness) | ❌ | ❌ | ✅ |
| Vacância Ponderada FII | ❌ | ❌ | ✅ |

#### Regras de negócio das assinaturas

- Upgrade/downgrade só tem efeito ao fim da vigência atual (pode ser solicitado a
  qualquer momento).
- **Não há cancelamento**: a assinatura permanece válida até a data de expiração.
- Não pode haver duas assinaturas ativas simultâneas para o mesmo usuário.
- O usuário pode ativar/desativar a renovação automática a qualquer momento.
- **Não há reembolso**, exceto o direito de arrependimento de 7 dias previsto no CDC.
- Assinatura expirada equivale, para todos os efeitos, ao término do acesso (sem plano ativo).
- Pagamento via Asaas — **exclusivamente Cartão de Crédito** nesta fase (Pix e Boleto
  não estão disponíveis — ver `CLAUDE.md`, "Forma de Pagamento").
- Checkout hospedado pelo Asaas (sem captura/tokenização de cartão no front-end).

```mermaid
sequenceDiagram
    participant U as Usuário
    participant FE as /subscription
    participant API as POST /api/assinaturas/checkout
    participant AS as Asaas (Checkout hospedado)

    U->>FE: clica em "Assinar" (plano Básico, ciclo mensal/anual)
    FE->>API: cria checkout (planoCodigo, ciclo)
    API->>API: verifica se já existe assinatura ativa
    alt já existe assinatura ativa
        API-->>FE: 409 — rejeita
    else sem assinatura ativa
        API->>AS: cria customer (se necessário) + checkout (CREDIT_CARD, RECURRENT)
        AS-->>API: checkoutUrl
        API-->>FE: checkoutUrl
        FE->>AS: window.open(checkoutUrl) — pagamento ocorre 100% no Asaas
    end

    Note over AS,API: Webhook assíncrono (fonte da verdade)
    AS->>API: POST /api/webhooks/asaas — SUBSCRIPTION_CREATED
    API->>API: religa ao usuário via externalReference (usuario_id:planoCodigo:ciclo)
    API->>API: cria a assinatura local já como ATIVA
```

#### Status

Funcional para o plano **Básico** — checkout real via Asaas (Cartão de Crédito,
recorrente) integrado em `/subscription` e `/planos`. **Profissional** e **Completo** seguem
como "Em breve" (botão de assinatura desabilitado) até a precificação/escopo desses
planos ser finalizado.

**Limitação conhecida, documentada deliberadamente**: a assinatura local é ativada no
evento `SUBSCRIPTION_CREATED` do webhook (quando o Asaas cria a assinatura recorrente a
partir do checkout concluído), não apenas após a confirmação do primeiro pagamento
(`PAYMENT_CONFIRMED`/`PAYMENT_RECEIVED`). Isso replica o comportamento já existente no
fluxo de `POST /api/assinaturas` (que também ativa imediatamente). Não existe nenhuma
linha local de `assinatura` antes da confirmação — em vez de um status "pendente", a
rota de checkout codifica `usuario_id:planoCodigo:ciclo` no campo `externalReference` do
Checkout, e só o webhook cria o registro local, já como `ATIVA`. Pendente de validação em
sandbox: confirmar que o Asaas propaga o `externalReference` enviado na criação do
Checkout para o campo `subscription.externalReference` do payload de
`SUBSCRIPTION_CREATED`.

### 4.7 Notificações por E-mail

O usuário recebe e-mail nos seguintes eventos: boas-vindas (com link de confirmação de
cadastro) e redefinição de senha. O sistema de envio tem failover entre provedores (ver
decisão técnica em `CLAUDE.md`) — relevante ao produto apenas como garantia de
confiabilidade: se um provedor falhar, o usuário não percebe, o e-mail chega de qualquer
forma; se todos falharem, o usuário recebe uma mensagem amigável na tela, nunca um erro
técnico.

### 4.8 Backtesting de Sinais (Backlog — não implementado)

**Objetivo**: permitir que o usuário avalie como os sinais do Veredito Invest teriam se
comportado em períodos passados, usando apenas informações disponíveis na época.

**Cenário de uso**: "Como o Veredito Invest teria avaliado XPTO3 nos últimos 12 meses?"

O sistema deveria: obter o histórico de preços e dados fundamentalistas do período;
recalcular os indicadores usando apenas dados disponíveis em cada data histórica; gerar
os sinais correspondentes; simular operações a partir desses sinais; avaliar o resultado
de cada operação; apresentar métricas consolidadas (lista de sinais com data, métricas de
performance, comparação com benchmarks como o Ibovespa).

**Status**: não será implementado agora — mantido aqui como especificação para o futuro.

---

## 5. Requisitos Funcionais

| ID | Requisito |
|---|---|
| RF-01 | O sistema deve permitir registro, login, logout e exclusão (soft delete) de conta. |
| RF-02 | O sistema deve permitir adicionar, editar e remover ativos da carteira do usuário. |
| RF-03 | O sistema deve bloquear a edição de um ativo da carteira para um ticker já presente em outro item do mesmo usuário. |
| RF-04 | O sistema deve calcular e exibir, por ativo, o total médio investido, o total atual de mercado e o ganho/perda (R$ e %). |
| RF-05 | O sistema deve calcular um veredito consolidado (ALERTA FORTE FAVORÁVEL / ALERTA FAVORÁVEL / AGUARDAR / ALERTA DESFAVORÁVEL / ALERTA FORTE DESFAVORÁVEL) por ativo, a partir do score técnico médio. |
| RF-06 | O sistema deve ocultar o veredito composto quando o score estiver na faixa neutra, exibindo apenas "AGUARDAR". |
| RF-07 | O sistema deve restringir indicadores e mercados de acordo com o plano de assinatura do usuário. |
| RF-08 | O sistema deve permitir contratar, consultar e gerenciar (ativar/desativar renovação) uma assinatura. |
| RF-09 | O sistema deve enviar e-mail de boas-vindas no cadastro e de redefinição de senha quando solicitado. |
| RF-10 | O sistema deve exibir uma vitrine pública (onboarding) com um exemplo real de análise, sem necessidade de login. |

## 6. Requisitos Não-Funcionais

| ID | Requisito |
|---|---|
| RNF-01 | **Confiabilidade de e-mail**: falha em um provedor de envio não deve impedir o envio (failover automático) nem travar a navegação do usuário. |
| RNF-02 | **Performance de análise**: a tela que lista todos os ativos da carteira deve buscar a análise de todos os tickers em poucas requisições, não uma por ativo, para não sobrecarregar o provedor de dados de mercado conforme carteiras crescem. |
| RNF-03 | **Segurança**: toda comunicação com o serviço externo de análise deve ser autenticada e informar o plano efetivo do usuário, para que dados restritos por plano não sejam expostos. |
| RNF-04 | **Conformidade legal**: tratamento de dados pessoais conforme LGPD; encerramento de conta com período de carência de 30 dias antes de exclusão definitiva. |
| RNF-05 | **Acessibilidade**: telas com ARIA labels e navegação por teclado. |
| RNF-06 | **Mobile-first**: toda interface deve ser responsiva, com a navegação principal otimizada para uso em celular. |
| RNF-07 | **Transparência de cálculo**: todo valor agregado (totais de carteira, score, ganho/perda) deve ser acompanhado do cálculo que o originou, nunca apenas do resultado. |

---

## 7. Regras de Negócio (consolidado)

1. Quantidade e preço médio de um item de carteira podem ser `0` simultaneamente (posição
   ainda sem registro), mas não podem ser negativos; havendo quantidade positiva, o preço
   médio não pode ser `0`.
2. Não é permitido editar o ticker de um item de carteira para um valor que já exista em
   outro item do mesmo usuário.
3. O veredito de compra/venda considera apenas o score técnico — o score fundamentalista
   é informativo.
4. Score entre -20 e +20 é considerado neutro e exibido apenas como "AGUARDAR", nunca como
   COMPRA ou VENDA.
5. Indicadores fora do plano contratado pelo usuário são exibidos com indicação de
   bloqueio, nunca com dado inventado ou zerado sem explicação.
6. Upgrade/downgrade de plano só entra em vigor ao final do ciclo vigente.
7. Não há cancelamento de assinatura — ela permanece válida até a data de expiração; não
   há reembolso, exceto o direito de arrependimento de 7 dias (CDC).
8. Não pode haver duas assinaturas ativas simultâneas para o mesmo usuário.
9. Assinatura expirada equivale ao plano Grátis para todos os efeitos.
10. Conta excluída pelo usuário entra em período de carência de 30 dias antes da exclusão
    definitiva; login durante esse período reativa a conta automaticamente.
11. Apenas maiores de 18 anos podem manter conta ativa na plataforma.

---

## 8. Roadmap e Status das Funcionalidades

### 8.1 Implementado e funcional

| Feature | Status |
|---|---|
| Autenticação (login, registro, logout) | ✅ |
| Perfil do usuário (visualização e edição) | ✅ |
| Soft delete de conta com 30 dias de graça | ✅ |
| Reativação de conta | ✅ |
| Fluxo de alteração de senha por e-mail | ✅ |
| Carteira (adicionar, listar, editar, remover ativos) | ✅ |
| Bloqueio de ticker duplicado ao editar item da carteira | ✅ |
| Totais explícitos (médio/atual) e ganho/perda por ativo na carteira | ✅ |
| Assinaturas — criar, listar, histórico, ativar/desativar renovação, webhook | ✅ |
| Checkout Asaas (Cartão de Crédito, recorrente) para o plano Básico | ✅ (aguarda teste manual contra o sandbox do Asaas) |
| Análise de ativos (técnica, fundamentalista, completa) | ✅ |
| Veredito consolidado com ocultação de sinal neutro | ✅ |
| Bloqueio visual de indicadores fora do plano | ✅ |
| Onboarding público com exemplo real (PETR4) | ✅ |
| Sistema de e-mail com failover | ✅ |
| Templates de e-mail (reset de senha, boas-vindas) | ✅ |
| Termos de Uso (20 seções, LGPD, OFAC) | ✅ Atualizado Junho 2026 |
| Política de Privacidade (16 seções, LGPD completa) | ✅ Atualizado Junho 2026 |
| Limpeza automática de contas inativas (rotina) | ✅ (sem agendamento automático configurado ainda) |
| Preços de planos dinâmicos (vindos do banco) | ✅ |

### 8.2 Pendente / não implementado

| Item | Observação |
|---|---|
| Migração de dados do modelo legado de assinatura para o novo | Aguarda instrução explícita. |
| Descontinuação do modelo legado de assinatura | Aguarda instrução explícita. |
| Emissão de nota fiscal ao cliente | Fora do escopo deste MVP. |
| Bloqueio/liberação de recursos por plano na origem dos dados (provedor de mercado) | O front-end já trata a ausência do dado (cadeado); falta o provedor de dados implementar a restrição. |
| Agendamento automático de limpeza de contas inativas | Rotina pronta; falta configurar o agendamento externo. |
| Integração de CPF/data de nascimento no cadastro | Campos já existem no banco; ainda não expostos no formulário de cadastro. |
| Notificações em tempo real | Planejado, não implementado. |

### 8.3 Backlog

| Item | Descrição |
|---|---|
| Backtesting de sinais | Ver seção 4.8. Não será implementado agora. |

---

## 9. Termos de Uso e Política de Privacidade

**Fonte da verdade**: as páginas `/terms` e `/privacy` do produto (arquivos de código,
não documentos paralelos).

### 9.1 Pontos críticos dos Termos de Uso (versão Junho 2026)

- 20 seções. Plataforma exclusivamente informacional.
- Produto opera inicialmente com ativos da B3. Futuramente: Nasdaq, criptoativos, forex.
- Não é banco, corretora, consultora nem analista de valores mobiliários.
- Cadastro exige CPF e data de nascimento (verificação de identidade e idade).
- Maiores de 18 anos apenas. Encerramento imediato de conta de menores, sem reembolso.
- Renovação automática de assinatura. Cancelamento sem reembolso proporcional, exceto os
  7 dias de direito de arrependimento previstos no CDC.
- Vedação expressa de redistribuição, revenda e uso para consultoria a terceiros.
- Sujeito a sanções internacionais: OFAC, ONU, UE, Reino Unido.
- Encerramento de conta: período de carência de 30 dias (soft delete).
- Foro: Comarca de Guarulhos/SP.

### 9.2 Pontos críticos da Política de Privacidade (versão Junho 2026)

- 16 seções. Conformidade com a LGPD (Lei 13.709/2018).
- Controlador: Inavan Serviços, Guarulhos/SP.
- Dados coletados incluem CPF e data de nascimento.
- Bases legais: contrato, obrigação legal, legítimo interesse e consentimento.
- Perfilamento automatizado (art. 20 LGPD) com direito à revisão.
- Seção de IA: modelos alimentados por fontes externas; resultados não são recomendação.
- Retenção: dados excluídos em 30 dias após o encerramento definitivo; registros de
  acesso retidos por 6 meses (Marco Civil da Internet, art. 15).
- Transferência internacional de dados com salvaguardas LGPD.

---

## 10. Aspectos Legais e Institucionais

- **Razão social operadora**: Inavan Serviços.
- **Sede**: Guarulhos/SP.
- **Contato legal**: `legal@vereditoinvest.com.br`.
- **Foro**: Comarca de Guarulhos/SP.
- Toda comunicação de produto deve manter o disclaimer informacional (seção 1.3) e evitar
  qualquer linguagem que sugira recomendação de investimento.
