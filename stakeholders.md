# Stakeholders & Dependências Externas — Veredito Educacao (Conteúdo e Marketing)

Educacao, videos, marketing e posicionamento. Sem código de aplicação.

> Lido pela skill `start-day-briefing` para identificar o que pode travar o dia
> e não depende de mim. Atualizado pela `end-day-closure` quando um alinhamento
> ou uma dependência muda.

---

## Time

| Pessoa | Papel | Observação |
|---|---|---|
| Ivan | Desenvolvedor, PO e operacao | Único responsável. Não ha revisor externo de código — o que torna teste automatizado e documentação a única rede de segurança. |

## Dependências externas

| Dependência | Tipo | O que fornece | Criticidade |
|---|---|---|---|
| Advogado / Compliance (CNPI) | Externo - regulatório | Credenciamento CNPI. BLOQUEIO CRITICO: sem definicao juridica, conteúdo que analisa ativo não pode ser publicado. | CRITICA - trava a publicação |
| CVM / APIMEC | Externo - regulatório | Regras de quem pode recomendar investimento. Define a linha editorial. | CRITICA - risco legal |
| YouTube | Externo - canal | Canal de distribuicao dos videos. Metadados e SEO. | Media - canal principal |
| Pesquisa de publico (n=19) | Interno - evidencia | Única base empírica sobre o publico. Afirmacao sem essa fonte é hipótese. | Media - limita afirmacoes |
| veredito-front / veredito-api | Interno | Produto que o conteúdo referência. Mencao no máximo 1x por video. | Baixa |

## Alinhamentos recentes

### 2026-12-05 — (interno)

- Comunicado: primeiro `end-day-closure` executado com sucesso — estrutura documental validada (meetings/, PRD status, HISTORICO.md, stakeholders.md).
- Ação acordada: manter rotina diária de `end-day-closure`; commit das mudanças de documentação pendentes.
- Follow-up: rodar `/start-day-briefing` amanhã e confirmar abertura com status real.

### 2026-09-16 — (interno)

- Comunicado: estrutura de memória documental padronizada nos 4 sub-projetos.
- Ação acordada: passar a rodar `end-day-closure` ao fim de cada dia de trabalho.
- Follow-up: validar na primeira execução real da skill.

> Registros anteriores a 2026-09-16: **pendente de validação** — não havia este
> arquivo, entao alinhamentos passados não foram registrados em lugar rastreavel.

