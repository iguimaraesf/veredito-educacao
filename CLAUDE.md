# CLAUDE.md — Veredito Educação

Educação, vídeos e marketing do Veredito Invest.
Produto técnico: ver `CLAUDE.md` de veredito-api / veredito-front / veredito-orquestrador.

## Leia primeiro

| Preciso de… | Arquivo |
|---|---|
| Linha do tempo do projeto — o que mudou, quando e por que | `docs/HISTORICO.md` |
| Registro por sessão de trabalho (`AAAA-MM-DD_session.md`) | `meetings/` |
| Dependências externas e o que pode travar o trabalho | `stakeholders.md` |
| **Vale a pena investir? Custos e critérios de parada** | `docs/BUSINESS_CASE.md` |
| Posicionamento, personas e pilares | `docs/BUSINESS_MODEL_PLAN.md` |
| Por que algo está do jeito que está | `docs/DECISOES.md` |
| **Business Model Canvas v1.0 (raiz)** | `../docs/BUSINESS_MODEL_CANVAS.md` |
| **Backlog do credenciamento CNPI (raiz)** | `../docs/BACKLOG_CREDENCIAMENTO_CNPI.md` |
| Mapa das pastas | `README.md` |
| Evidência sobre o público | `pesquisa/README.md` |
| O que pode e o que não pode ser dito | `marketing/estrategia/LINHA_EDITORIAL.md` |
| O que o produto é | `produto/README.md` |

## Skills

Invocar antes de produzir o artefato correspondente:

| Skill | Quando |
|---|---|
| `roteiro-video` | Criar ou revisar `marketing/VIDEOS/NN-*/ROTEIRO.md` |
| `plano-de-aula` | Mexer em `marketing/plano-de-aulas/`, aulas, objetivos, duração |
| `metadados-youtube` | Título, descrição, tags, thumbnail, SEO |

## Regras invioláveis

1. Nunca "compra"/"venda" → **favorável** / **desfavorável**.
2. Nunca prometer rentabilidade, prever preço ou apontar ativo como oportunidade.
3. Disclaimer de não-recomendação em todo vídeo e descrição.
4. Nunca clickbait, urgência artificial ou inimigo fabricado.
5. Crítica sempre à técnica, nunca à pessoa.
6. Menção ao app no máximo uma vez por vídeo, como referência — não como oferta.
7. Não desqualificar consultor financeiro nem sugerir que o app desequilibra o
   mercado (conformidade CADE).
8. Afirmação sobre o público só com fonte em `pesquisa/` (n=19). Sem fonte, hipótese.
9. Nenhum preço dito em voz alta em vídeo. Só o Básico (R$ 19,90) é cobrável hoje.
9. Métricas medem compreensão e uso — **nunca o lucro do usuário**.

## Duas trilhas — não misturar

| | A — Canal aberto | B — Curso do app |
|---|---|---|
| Onde | `marketing/estrategia/` + `marketing/VIDEOS/` | `marketing/plano-de-aulas/` |
| Funil | Topo/meio — aquisição | Fundo — ativação e retenção |
| Meta | Inscrito | Assinante que usa |

## Somente leitura

`marketing/tecnicas-cursos/` (metodologia-fonte) e `produto/` (fonte de verdade do app).
Aplicações vão para `marketing/plano-de-aulas/`, `marketing/estrategia/` ou `marketing/VIDEOS/`.

## Ao final de cada execução

- Atualizar `docs/DECISOES.md` se alguma decisão mudou, e `docs/BUSINESS_CASE.md` se
  custo, prazo ou premissa financeira mudaram.
- Manter este arquivo enxuto: o que for procedimento vira skill; o que for conteúdo
  vira `.md` na pasta certa.
- Não executar comandos git. Entregar a mensagem de commit e o PR em markdown.
