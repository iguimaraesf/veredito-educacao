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
| Advogado / Compliance (leitura regulatória) | Externo - regulatório | **Consulta pontual**, não credenciamento. Confirmar que "o critério é do usuário, o processo é determinístico" não configura distribuição de análise (ver D29). | Media - risco legal residual, sem travar a publicação |
| YouTube | Externo - canal | Canal de distribuicao dos videos. Metadados e SEO. **A conta ainda não existe:** criar canal, handle, logo, banner e a sessão `Escolha de Carteira` é pré-requisito de qualquer publicação (`marketing/producao/GUIA_CRIACAO_CANAL.md`). | **Alta - trava a publicação do IND-F3-01, já montado** |
| Pesquisa de publico (n=19) | Interno - evidencia | Única base empírica sobre o publico. Afirmacao sem essa fonte é hipótese. | Media - limita afirmacoes |
| veredito-front / veredito-api | Interno | Produto que o conteúdo referência. Mencao no máximo 1x por video. | Baixa |

> **CVM / APIMEC deixou de ser dependência.** Em 08/12/2026 decidiu-se não credenciar
> analista nem casa de análise: a recomendação vem dos critérios do usuário, aplicados por
> processos determinísticos (`docs/DECISOES.md` D29). As regras da `LINHA_EDITORIAL.md`
> continuam valendo — no vídeo, por D23 (exceção educacional, art. 13 §2º).

## Alinhamentos recentes

### 2026-12-08 — Fim do credenciamento CNPI (D29)

- Comunicado: o produto não precisará de analista CNPI. Critérios e metas são do usuário; o
  Veredito aplica processos determinísticos. Derruba D22 (credenciar a PJ), D24 (segunda PJ
  de análise), D26 (comparativo de estruturas) e o backlog de fila de revisão do analista.
  Encerra P16–P19 como sem efeito. Remove o bloqueio de calendário (Santander até abr/2027)
  que suspendia este repositório.
- Ação acordada: manter D23 e a regra de linguagem favorável/desfavorável no conteúdo; abrir
  no produto a pergunta P8 (perfil com objetivo, prazo e tolerância a risco), que passa a ser
  o mecanismo da recomendação; deixar explícita nos termos de uso a fronteira entre "ordem
  do usuário" (`src/lib/ordens/`) e "recomendação da plataforma".
- Follow-up: consulta pontual a advogado de mercado de capitais (sem custo de credenciamento
  na mesa); revisar os termos de uso do front, que hoje afirmam que a plataforma não é
  registrada na CVM.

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

