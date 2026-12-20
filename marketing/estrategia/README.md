# Estratégia

Decide **o que** se fala, **para quem** e **em que ordem**. Antes de escrever
qualquer roteiro, passe por aqui.

| Arquivo | Responde | Estado |
|---|---|---|
| `LINHA_EDITORIAL.md` | O que o canal fala e o que nunca fala | ✅ v1.1 — revisado 12/12/2026 (D35) |
| `POSICIONAMENTO_E_TOM.md` | Identidade, tom de voz, frases-âncora | ✅ |
| `FUNIL_CONTEUDO.md` | Curioso → visitante → lead → cliente → fã | ✅ |
| `BRIEFING_ESTRATEGICO.md` | Contexto, promessa, concorrentes, obrigatoriedades | ✅ |
| `SEO_E_METADADOS.md` | Palavras-chave, título, descrição, tags, thumbnail | ✅ v1 |
| `ESTRATEGIA_SERIE.md` | Por que série e não vídeos soltos | ✅ |
| `SERIE_INDICADORES.md` | **Plano da Série dos Indicadores** (66 vídeos, um por indicador): ritual de 9 blocos, ondas, nomenclatura, termos proibidos (§6.1), calibração de fala | ✅ v1.1 — revisado 12/12/2026 (D35) |
| `PROMPT_BASE_NIGHTCAFE.md` | Estilo visual canônico das imagens da série (paleta, traço, formato 4:5) | ✅ v1 |
| `ESTRATEGIA_100_VIDEOS.md` | As 10 técnicas e a distribuição | ✅ |
| `KPIS.md` | O que medir e com que meta | ⚠️ metas a revisar |

## Ordem de uso

```
LINHA_EDITORIAL → FUNIL_CONTEUDO → BRIEFING_ESTRATEGICO
      → ../producao/ROTEIROS_PADRAO → ../VIDEOS/NN-.../ROTEIRO.md
      → SEO_E_METADADOS → publicar → KPIS
```

## Atenção: duas trilhas distintas

Este repositório contém **duas** frentes de conteúdo, e elas não são a mesma coisa:

| | Trilha A — Canal aberto | Trilha B — Curso do app |
|---|---|---|
| Onde | `estrategia/` + `VIDEOS/` | `plano-de-aulas/` |
| Escopo | 100 vídeos, tema amplo | 15 módulos sobre usar o app |
| Público | Quem ainda não conhece | Quem já é (ou quase é) assinante |
| Funil | Topo e meio — aquisição | Fundo — ativação e retenção |
| Objetivo | Inscrito | Assinante que usa e permanece |

Não misture: um vídeo do canal aberto que vira tutorial do app perde o topo de funil;
uma aula do curso que vira pitch perde a função didática. Ver `../../docs/DECISOES.md`.

**Exceção registrada (D32):** a **Série dos Indicadores** é Trilha A com função de ativação
(ensina a escolher o que a tela mede). Ela tem numeração própria (`VIDEOS/IND-*`), não
pertence ao curso, e a regra de não misturar continua válida para os demais vídeos —
`SERIE_INDICADORES.md` §7.
