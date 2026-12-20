# Veredito Educação

Conteúdo educacional, vídeos e marketing do **Veredito Invest** — o aplicativo de
apoio à análise de investimentos em renda variável.

> Missão: transformar ruído em clareza.
> Princípio: **você aprende, você vê os sinais, você decide.**

---

## Mapa das pastas

```
veredito-educacao/
├── CLAUDE.md              Instruções para a IA (enxuto)
├── docs/
│   ├── BUSINESS_CASE.md        Vale a pena investir? Custos, cenários, critérios de parada
│   ├── BUSINESS_MODEL_PLAN.md  Posicionamento, personas e pilares de conteúdo
│   ├── ANALISE_COMPETITIVA.md  Mapa de concorrentes
│   ├── PRD.md                  Visão de conteúdo e funil (ver aviso no topo do arquivo)
│   └── DECISOES.md             Contradições encontradas e como foram resolvidas
├── .claude/skills/        roteiro-video · plano-de-aula · metadados-youtube
│
├── produto/               📖 REFERÊNCIA — o que o app é (não editar)
├── pesquisa/              🔬 EVIDÊNCIA — público, concorrentes, entrevistas (n=19)
│
└── marketing/
    ├── tecnicas-cursos/   📖 REFERÊNCIA — metodologia-fonte (não editar)
    ├── estrategia/        🎯 O que se fala, para quem, em que ordem
    │   └── SERIE_INDICADORES.md   plano da Série dos Indicadores (66 vídeos)
    ├── producao/          🎬 Como gravar, editar e publicar
    │   └── recursos/      📎 Materiais de apoio das aulas + guia dos 66 indicadores + banco de exemplos
    ├── plano-de-aulas/    📚 Trilha B — curso de 16 aulas (1h56)
    └── VIDEOS/            🎥 Trilha A — roteiros por vídeo + backlog
        ├── BACKLOG.md               curso + Trilha A pura (numeração 01–16)
        └── BACKLOG_INDICADORES.md   Série dos Indicadores (IND-*, 66 vídeos)
```

## Por onde começar

| Se você quer… | Vá para |
|---|---|
| Entender o projeto inteiro | `docs/PRD.md` |
| **Decidir se vale a pena continuar investindo** | `docs/BUSINESS_CASE.md` |
| Saber por que alguém pagaria (ou cancelou) | `pesquisa/publico/analise-entrevista-keller.md` |
| Saber por que algo mudou | `docs/DECISOES.md` |
| Gravar o próximo vídeo | `marketing/VIDEOS/BACKLOG.md` → `marketing/producao/README.md` |
| Gravar um vídeo de indicador | `marketing/estrategia/SERIE_INDICADORES.md` → `marketing/VIDEOS/BACKLOG_INDICADORES.md` |
| Escolher o exemplo do vídeo | `marketing/producao/recursos/BANCO_EXEMPLOS_MICRONEGOCIOS.md` |
| Consultar o que um indicador mede | `marketing/producao/recursos/RITUAIS_INDICADORES_FUNDAMENTALISTAS.md` |
| Escrever um roteiro | `marketing/estrategia/LINHA_EDITORIAL.md` → `marketing/producao/ROTEIROS_PADRAO.md` |
| Planejar uma aula | `marketing/plano-de-aulas/00-plano_aula_veredito_invest.md` |
| Descobrir algo sobre o público | `pesquisa/README.md` |
| Publicar no YouTube | `marketing/estrategia/SEO_E_METADADOS.md` + `marketing/producao/GUIA_CRIACAO_CANAL.md` |
| Criar/organizar o canal e as sessões (playlists) | `marketing/producao/GUIA_CRIACAO_CANAL.md` |
| Estudar a metodologia | `marketing/tecnicas-cursos/README.md` |

## As duas trilhas

| | **A — Canal aberto** | **B — Curso do app** |
|---|---|---|
| Onde | `marketing/estrategia/` + `marketing/VIDEOS/` | `marketing/plano-de-aulas/` |
| Escopo | 100 vídeos, tema amplo | 15 módulos sobre usar o app |
| Público | Quem ainda não conhece | Quem já assina (ou quase) |
| Funil | Topo e meio — aquisição | Fundo — ativação e retenção |
| Meta | Inscrito | Assinante que usa e permanece |

O vídeo 01 ("Sou ou Não Sou") pertence às duas: abre o canal e é a aula 0 do curso. No canal, ele
entra como **um vídeo fora de sessão** quando houver massa crítica — não como playlist de
credibilidade (D37, 20/12/2026).

A **Série dos Indicadores** (66 vídeos, um por indicador) é Trilha A com função de ativação —
exceção registrada em `docs/DECISOES.md` D32. Ela tem backlog e numeração próprios
(`IND-*`), não pertence ao curso e não consome os números 01–16.

## Regras que valem para tudo

1. Nunca "compra"/"venda" → **favorável** / **desfavorável**.
2. Nunca prometer rentabilidade nem prever preço.
3. Disclaimer de não-recomendação em todo vídeo.
4. Nunca clickbait nem urgência artificial.
5. Crítica à técnica, nunca à pessoa.
6. Afirmação sobre o público só com fonte em `pesquisa/`.

Lista completa em `docs/BUSINESS_CASE.md` §9 (riscos) e `marketing/estrategia/LINHA_EDITORIAL.md`.

## Estado atual

| Frente | Estado |
|---|---|
| Base de pesquisa indexada | ✅ |
| Linha editorial e SEO | ✅ v1 |
| Plano de aulas (16 vídeos) | ✅ v2 |
| Guia de edição do canal | ✅ |
| Guia de criação do canal (identidade + sessões) | ✅ v2.0 (20/12) — canal a criar no YouTube |
| Vídeos 01 a 03 | ✅ prontos para gravar |
| Vídeo 04 | ✅ roteiro pronto · falta a folha diagramada em PDF |
| Recursos de apoio (5) | ✅ conteúdo pronto · arte a produzir |
| IND-F3-01-ROE | 🟠 **montado (1:48)** · pacote de publicação pronto, a publicar |
| IND-F3-02-MARGEM-OPERACIONAL | ✅ roteiro pronto (a gravar) |
| Vídeos IND-F3-03 em diante | ⚪ backlog |
| Metas de KPI · Instagram · frequência | ❌ dependem do Ivan (`docs/DECISOES.md`) |

### Registro (20/12)
- Canal organizado por **sessões** (D37): ativa `Escolha de Carteira — fundamentalistas`; planejada
  `Reversão e Momento`. Guia v1 de criação do canal excluído → `marketing/producao/GUIA_CRIACAO_CANAL.md`
- Pacote de publicação passa a ser artefato por vídeo (`VIDEOS/IND-*/PUBLICACAO.md`)

### Correções recentes (12/12)
- `dividend_cagr_5a` → **Plano Profissional** (não Completo)
- `amplitude_anual` → **Plano Profissional**
- Preço Básico = **R$ 49,90** (mensal) / R$ 499 (anual)
- Nomes na tela: **Básico / Profissional / Completo** (IA → Completo, Gratuito → Básico)

---

Os quatro primeiros vídeos formam um arco fechado e podem ser gravados e publicados
antes do resto estar escrito.
