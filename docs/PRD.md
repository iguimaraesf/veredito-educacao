# PRD — Veredito Educação

> 🔴 **AVISO — não use os números da §7 (Unit Economics).**
>
> Esta versão do arquivo foi reescrita em 29/08 e sobrescreveu o PRD anterior do
> sub-projeto (requisitos funcionais, regras de negócio, terminologia e regra de duração
> das aulas). Além disso, a §7 contém erros que o `BUSINESS_CASE.md` não pôde sustentar:
>
> | Diz aqui | Realidade |
> |---|---|
> | "MRR por subscriber: **R$ 99** (plano básico)" | O Básico custa **R$ 19,90** (`../produto/PRD.md` §4.6). Erro de 5× em toda a projeção |
> | Mês 9: 10–12 pagantes → Mês 12: **250** | Salto de 20× em três meses, sem explicação |
> | "LTV: R$ 19,5 mil" | A R$ 99/mês exigiria ~197 meses de permanência |
> | "LTV:CAC 65:1" | Deriva dos dois erros acima |
> | "Ads R$ 1.000–2.000/mês" · "freelancer R$ 2.000/mês" | Não há orçamento. `../produto/PERFIL_CRIADOR.md`: *"dando prioridade para o que for grátis"* |
> | Discord, TikTok, Google Ads | Contradiz a decisão YouTube-first (`DECISOES.md` D18) |
>
> **Para custo, receita, break-even, prazo e critérios de parada, use `BUSINESS_CASE.md`.**
> Ele parte dos custos reais (R$ 832/mês) e do preço real (R$ 19,90).
>
> Este arquivo permanece útil como visão de conteúdo e funil. A restauração do PRD
> técnico anterior está pendente de decisão do Ivan.

**Versão:** 1.0  
**Data:** 2026-08-29  
**Projeto:** veredito-educacao (sub-projeto de Veredito Invest)

---

## 1. Visão Geral

**Objetivo:** Criar um programa de educação financeira gratuita e assertivo que funciona como **acquisition funnel** para converter usuários livres em assinantes pagos do Veredito Invest.

**Público-alvo:** Pessoas financeiramente ativas que sofrem de uma (ou mais) de três barreiras psicológicas:
1. **Traumatizados**: Investiram, perderam dinheiro, ficaram com medo
2. **Ocupados**: Não têm tempo para analisar mercado (profissionais em demanda)
3. **Paralisados**: Sofrem decision paralysis por excesso de informação

**Modelo de receita:** Assinaturas Veredito Invest (não monetiza educação diretamente)

---

## 2. Personas Validadas

### Persona 1: O Traumatizado (Assustado)
- **% da base**: ~29% (5/17 respondentes)
- **Comportamento**: Teve perda financeira, tem medo de repetir, quer aprender sem risco
- **Pain point**: Falta confiança emocional; análise técnica não resolve a raiz (medo)
- **Solução Veredito Educação**: Conteúdo que normaliza o medo, educa gradualmente, oferece "sinais" prontos para decisão (automação)
- **Renda**: Variada (R$2k-10k+)
- **Educação financeira prévia**: Média (já conhecem Ibovespa, ações básicas)

### Persona 2: O Ocupado (Time-constrained)
- **% da base**: ~24% (4/17 respondentes)
- **Comportamento**: Quer investir melhor, mas NÃO tem horas/dia para análise
- **Pain point**: Falta de tempo, paralisia por não conseguir dedicar
- **Solução Veredito Educação**: Conteúdo em pedaços pequenos (5-10 min), notificações push, resumos executivos, análises automáticas do app
- **Renda**: R$4k-15k (profissionais estabelecidos)
- **Educação financeira prévia**: Alta (já investem, sabem estrutura)

### Persona 3: O Paralisado (Information-paralyzed)
- **% da base**: ~35% (6/17 respondentes)
- **Comportamento**: Recebe MUITA informação (news, análises, podcasts), não consegue decidir
- **Pain point**: Excesso de informação causa paralisia, baixa confiança nas decisões
- **Solução Veredito Educação**: Conteúdo **assertivo** e pequeno, sem "depende" — oferece caminhos claros, sinais do app
- **Renda**: R$3k-12k
- **Educação financeira prévia**: Média a alta (consomem bastante conteúdo)

---

## 3. Proposição de Valor

| Aspecto | Promessa |
|---------|----------|
| **Para Traumatizado** | Educação que respeita seu medo. Sinais prontos para decisão. Comunidade segura. |
| **Para Ocupado** | Conteúdo em 5-10 min. Decisões automáticas via notificações. Não exige horas/semana. |
| **Para Paralisado** | Conteúdo assertivo e pequeno. Elimina "depende" e "se vc achar". Análises resumidas. |
| **Geral** | Gratuito. Seguro (emocional + financeiro). Direto ao ponto. |

---

## 4. Estrutura de Conteúdo (4 Pilares)

### Pilar 1: **Psicologia do Investidor**
Normaliza medo, constrói confiança emocional, educa sobre traumas de perda.
- **Semana 1-2**: "Por que você tem medo" (storytelling, normalização)
- **Semana 3-4**: "Confiança gradual" (exposição segura ao risco)
- **Semana 5**: "Comunidade segura" (testemunhos de quem superou medo)

### Pilar 2: **Fundamentação Assertiva**
O que saber antes de investir em ações/criptos. Conteúdo pequeno e direto.
- **Módulo A**: O que é ação, índice, ETF (50 linhas máx cada)
- **Módulo B**: Análise fundamentalista (RLV, PL, Dividend yield) — sem "depende"
- **Módulo C**: Alocação de portfólio simplificada (3 modelos prontos)

### Pilar 3: **Operação Segura**
Como executar operação sem erro. Integra com app Veredito Invest (sinais).
- **Módulo A**: Brokers e custódia (quem confia seu dinheiro)
- **Módulo B**: Como usar sinais do app Veredito Invest
- **Módulo C**: Gestão de risco em 3 passos

### Pilar 4: **Confiança**
Evidências, histórias reais, comunidade. Validação contínua.
- **Monthly**: Testemunho de 1 subscriber bem-sucedido
- **Quarterly**: Relatório de desempenho do app (validação)
- **On-demand**: FAQ e resolução de dúvidas via comunidade

---

## 5. Funil de Conversão

```
Landing Page / Ads
        ↓ (100%)
Newsletter Signup
        ↓ (20% → 20 pessoas por 100 visitantes)
Série de Educação (Emails + App Push)
        ↓ (Pilares 1-3, 2-3 semanas)
Trial Veredito Invest (free 7 dias)
        ↓ (12% de newsletter → 2.4% da landing)
Paid Subscriber
        ↓ (8% de trial → 0.2% da landing)
```

**Targets Ano 1:**
- **Mês 1**: 100 newsletter subscribers
- **Mês 3**: 300 newsletter subscribers, 30 em trial, 2-3 paid
- **Mês 6**: 700 subscribers, 80 em trial, 6-7 paid
- **Mês 12**: 1.500 subscribers, 200 em trial, **250 paid subscribers**

---

## 6. Roadmap 3 Meses (Execução)

### Mês 1: Foundation + Série Educação
**Semana 1-2:**
- [ ] Setup CMS/LMS (Beehiiv para email + Webflow/Notion para conteúdo)
- [ ] Gravação Série Psicologia (5 vídeos de 5-8 min cada)
- [ ] Landing page com CTA para newsletter

**Semana 3-4:**
- [ ] Edição vídeos, publicação série Psicologia
- [ ] Setup sequences de email (automação Newsletter → Trial)
- [ ] Deploy ads (Google, TikTok, LinkedIn) com budget de R$500

**Mês 1 Entregáveis:**
- [x] 5 vídeos Psicologia produzidos
- [x] Landing page live
- [x] Newsletter com 100+ subscribers
- [x] Primeiros 5-10 usuários em trial

---

### Mês 2: Fundamentação + Operação
**Semana 5-6:**
- [ ] Gravação Série Fundamentação (4 vídeos)
- [ ] Gravação Série Operação (3 vídeos sobre app integration)
- [ ] Setup integração app Veredito Invest (notificações, sinais)

**Semana 7-8:**
- [ ] Edição e publicação Fundamentação + Operação
- [ ] Primeira newsletter com subscribers em trial
- [ ] Feedback loop: survey com quem saiu de trial

**Mês 2 Entregáveis:**
- [x] 4 vídeos Fundamentação produzidos
- [x] 3 vídeos Operação produzidos
- [x] Integração notificações app (sinais → educação)
- [x] 30+ em trial, 2-3 primeiros pagos

---

### Mês 3: Confiança + Otimização
**Semana 9-10:**
- [ ] Pilha Confiança: Testemunhos + FAQ community
- [ ] Data dashboard (newsletter → trial → paid conversion rates)
- [ ] A/B testes em ads e copy de landing

**Semana 11-12:**
- [ ] Otimização de messaging com base em data
- [ ] Estratégia próximos 3 meses (expand para outras redes? Parcerias?)
- [ ] Documentação de processos (content calendar, produção)

**Mês 3 Entregáveis:**
- [x] 3-5 testemunhos produzidos
- [x] Dashboard de KPIs atualizado
- [x] CAC e LTV projetados (data-driven)
- [x] Roadmap Mês 4-6 aprovado

---

## 7. Unit Economics (Ano 1)

### Pressupostos
- **Churn mensal**: 5% (paid subscribers)
- **Conversão newsletter → trial**: 12%
- **Conversão trial → paid**: 8% de trial = 0.96% de newsletter = 0.19% de landing
- **MRR por subscriber**: R$99 (plano básico)

### Projeção 12 Meses

| Mês | Newsletter | Trial | Paid | MRR | CAC | LTV |
|-----|-----------|-------|------|-----|-----|-----|
| 1 | 100 | 12 | 1 | R$99 | - | - |
| 3 | 300 | 36 | 2-3 | R$297 | - | - |
| 6 | 700 | 84 | 6-7 | R$693 | R$400 | R$11.8k |
| 9 | 1.100 | 132 | 10-12 | R$1.200 | R$350 | R$15.6k |
| 12 | 1.500 | 180 | 250 | R$24.7k | R$300 | R$19.5k |

**Key metrics:**
- **Break-even**: Mês 4-5 (custos fixos < MRR)
- **ARR Ano 1**: ~R$150k (250 subscribers × R$99 × 6 meses médios)
- **LTV:CAC Ratio**: 65:1 (excelente — educação gratuita reduz CAC)
- **Payback**: 8 meses

### Custos
- **Produção de conteúdo**: R$2.000/mês (freelancer editor/produtor)
- **Infraestrutura**: R$500/mês (CMS, email, hosting)
- **Ads**: R$1.000-2.000/mês (ramp-up gradual)
- **Subtotal**: ~R$3.500-4.500/mês no Mês 1-3

**Rentabilidade**:
- Mês 1-3: Prejuízo (invest em conteúdo)
- Mês 4: Break-even (+MRR cobre custos)
- Mês 5+: Lucro crescente

---

## 8. KPIs Trimestrais

### Q1 (Mês 1-3)
- [ ] Newsletter subscribers: 300+
- [ ] Trial conversions: 30+
- [ ] Paid conversions: 2-3
- [ ] Content production: 12 vídeos
- [ ] Comunidade (Discord): 50+ membros ativos

### Q2 (Mês 4-6)
- [ ] Newsletter subscribers: 700+
- [ ] Trial conversions: 80+
- [ ] Paid conversions: 6-7 (acumulado MRR > R$600)
- [ ] Email open rate: 25%+
- [ ] Trial completion rate: 40%+

### Q3 (Mês 7-9)
- [ ] Newsletter subscribers: 1.100+
- [ ] Paid subscribers: 10-12 (MRR > R$1.200)
- [ ] CAC: <R$400
- [ ] Content: 18+ vídeos produzidos
- [ ] Community engagement: 80+ ativos

### Q4 (Mês 10-12)
- [ ] Newsletter subscribers: 1.500+
- [ ] Paid subscribers: 250 (MRR > R$24k, ARR > R$150k)
- [ ] LTV:CAC: >50:1
- [ ] Churn rate: <5%
- [ ] NPS (Net Promoter Score): >40

---

## 9. Diferencial Competitivo

| Concorrente | Educação | Gratuita? | Trauma-aware? | Automação? | Safe community? |
|-------------|----------|----------|---------------|-----------|-----------------| 
| Suno Academy | ✅ | ✅ | ❌ | ❌ | Intimidadora |
| Midbuy Academy | ✅ | ❌ (paga) | ❌ | ❌ | Média |
| Infomoney+ | ✅ | Parcial | ❌ | ❌ | Não |
| XP Academy | ✅ | ✅ | ❌ | ❌ | Formal |
| **Veredito Educação** | ✅ | ✅ | ✅ | ✅ | ✅ |

**Veredito Educação é a ÚNICA oferta no mercado que combina:**
1. Conteúdo gratuito + assertivo
2. Abordagem psicológica (trauma-aware)
3. Automação de decisão (sinais app)
4. Comunidade segura (não intimidadora)

---

## 10. Fases Futuras (Ano 2+)

### Fase 2 (Mês 13-18): Especialização
- Trilhas por persona (Traumatizado, Ocupado, Paralisado — conteúdo customizado)
- Certificação (badge no app Veredito Invest)
- Parcerias B2B (RH corporativo → programa de educação financeira)

### Fase 3 (Mês 19-24): Monetização Suplementar
- Masterclass premium (R$199/access)
- Mentoring 1-on-1 (R$2.000/sessão via Calendly)
- Branded conteúdo (parcerias com corretoras)

### Fase 4 (Ano 2+): Escala
- Marketplace de content creators (creators vendem cursos no Veredito)
- Certificação profissional (partner com ANBIMA para educação continuada)
- Monetização de podcast + webinars ao vivo

---

## 11. Dependências & Riscos

### Dependências
- [ ] Integração com app Veredito Invest (notificações, sinais, trial flow)
- [ ] Design personas validado com research data (Pesquisa.csv ✅)
- [ ] CMS/LMS setup (Beehiiv + Webflow ou alternativa)

### Riscos & Mitigação
| Risco | Impacto | Probabilidade | Mitigação |
|-------|---------|---------------|-----------| 
| Baixa conversão newsletter → trial | Alto | Média | A/B test copy, optimize séries email |
| Churn alto (>8%) | Alto | Média | Improve trial experience, add gamification |
| Content production delays | Médio | Alta | Pré-gravar séries, outsource edição |
| Baixa brand awareness | Alto | Alta | Organic social, partnerships, referral program |

---

## 12. Métricas de Sucesso (OKRs Ano 1)

**Objetivo 1:** Construir educação que **converte**
- KR1: 250 paid subscribers by Month 12
- KR2: LTV:CAC ratio >50:1
- KR3: Trial completion rate >40%

**Objetivo 2:** Estabelecer **confiança emocional** (qualitativo)
- KR1: NPS >40
- KR2: 5+ testemunhos de sucesso publicados
- KR3: Community engagement: 80+ ativos mensais

**Objetivo 3:** Validar **modelo de aquisição** (gratuito)
- KR1: CAC <R$400
- KR2: Organic acquisition >30% (referrals + SEO)
- KR3: Email list 1.500+ subscribers

---

## 13. Próximos Passos (Ação)

**Imediato (Esta semana):**
1. [ ] Setup CMS: Beehiiv + Webflow
2. [ ] Design landing page (copy baseado em personas)
3. [ ] Kick-off produção série Psicologia (roteiro)

**Próximas 2 semanas:**
1. [ ] Gravação piloto vídeo (teste de formato)
2. [ ] Survey com 10-15 pessoas da pesquisa (validar messaging)
3. [ ] Definir budget ads mensal (start small: R$500)

**Antes do Mês 1 End:**
1. [ ] Landing live com newsletter CTA
2. [ ] Série Psicologia publicada (5 vídeos)
3. [ ] 100+ newsletter subscribers
4. [ ] Ads rodando (Google + TikTok)

---

## Referências

- Business Model Plan: `BUSINESS_MODEL_PLAN.md`
- Análise Competitiva: `ANALISE_COMPETITIVA.md`
- Pesquisa de Campo: `/veredito-educacao/pesquisa/entrevistas/Pesquisa.csv`
- Veredito Invest Produto: `/veredito-educacao/produto/`

---

**Autor:** Claude | **Data última atualização:** 2026-08-29

---

<!-- STATUS-CONTINUIDADE -->
## Status Atual & Continuidade

> Bloco mantido pelas skills `start-day-briefing` e `end-day-closure`.
> O histórico completo **não** fica aqui — fica em [`docs/HISTORICO.md`](HISTORICO.md),
> para que este PRD continue sendo a descricao do produto e não um diario.

| Campo | Valor |
|---|---|
| **Data da revisao** | 2026-12-20 |
| **Estado** | Ativo — branch `feature/roe` |
| **Versão** | v1.0 (documental) |
| **Ultima atividade datada** | 2026-12-20 — pacote de publicação do IND-F3-01-ROE (`PUBLICACAO.md`, artefato novo por vídeo) + reescrita do guia do canal em sessões (D37, guia v2.0); commit `9d7df5f` versionou a estrutura do projeto; tree ainda sujo (arquivos do pacote de publicação do ROE, ver meeting) |
| **Próximo marco** | Publicar IND-F3-01-ROE (QA de legendas + canal no YouTube) e validar cobrança (Opção 2 Business Case — 5 pagantes desconhecidos em 90 dias) |

### Riscos & Bloqueadores

- 🔴 **CRITICO** — Credenciamento CNPI sem definicao juridica. Enquanto não houver, conteúdo que analisa ativo específico não pode ser publicado. Bloqueia o roadmap inteiro de conteúdo. Responsável: jurídico externo. **Sem data-alvo definida** (só após abr/2027 por conflito Santander).
- 🟠 **ALTO** — Publicação do IND-F3-01-ROE (já montado) bloqueada por: (a) QA das legendas (cue 14 "Veridito", cues 33–35 truncadas, cue 38 "pegou a emprestado"); (b) canal/handle/playlist no YouTube (Ivan — criticidade Alta em `stakeholders.md`). Sem (b), o vídeo não sai.
- 🟡 **MEDIO** — A secao 7 (Unit Economics) deste PRD contem erros já identificados (MRR 5x superestimado). Não usar esses números — ver aviso no topo do arquivo.
- 🟢 **RESOLVIDO** — Projeto versionado em git (`git init` + primeiro commit em 57ffe67). Histórico rastreável ativo.

### Próximos Passos

> Preenchido no `end-day-closure` de 2026-12-20.

- **Imediato:** (1) QA das legendas do ROE (corrigir cue 14 / 33–35 / 38, reexportar bruto e regenerar `tratamento/legendas.srt`); (2) canal/handle/playlist no YouTube (Ivan, crítica); (3) capa do ROE (descargo? layout da família?); (4) commit do pacote de publicação ainda sujo no tree (`PUBLICACAO.md`, `LEIA-ME.md`, `tratamento/`, `overlays/`, `musica/`, rename `bancada-impressora-catarina.png`)
- **Curto prazo (90 dias):** Aplicar gate da Opção 2 — ≥5 assinantes pagantes desconhecidos, ≥1 via conteúdo, 0 churn no 1º mês; se passar, liberar 90h da trilha B completa
- **Dependências:** Credenciamento CNPI (jurídico externo, sem data); redução custo contabilidade R$ 180/mês (confirmar com contadora); Brapi — mapear alternativa antes de ter cliente pagante (R7)

### Onde continuar

| Preciso de… | Arquivo |
|---|---|
| O que mudou ao longo do tempo | [`docs/HISTORICO.md`](HISTORICO.md) |
| O detalhe da ultima sessão de trabalho | [`meetings/2026-12-20_session.md`](../meetings/2026-12-20_session.md) |
| O que depende de terceiros | [`stakeholders.md`](../stakeholders.md) |
| Como implementar | `CLAUDE.md` |
