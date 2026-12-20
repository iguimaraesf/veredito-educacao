# Produção

Como transformar estratégia em vídeo gravado e publicado.

| Arquivo | Para quê |
|---|---|
| `GUIA_EDICAO.md` | **Workflow do canal**: OBS → Audacity → CapCut, padrão de lettering e cores, estrutura de pastas |
| `recursos/` | Materiais de apoio dos módulos: folha de perfil, glossário, checklist de rotina, plano de uma página, infográfico |
| `ROTEIROS_PADRAO.md` | 6 templates de roteiro por técnica (7 coisas, Vs, tutorial, crítica, deep dive, narrativa) |
| `PEÇAS_SUPORTE.md` | Teaser, thumbnail, copy de YouTube, e-mail, CTA, card final |
| `GUIA_CRIACAO_CANAL.md` | **Canal**: propósito (funil de assinaturas, §1.1), identidade (nome, handle, logo, banner, paleta), sessões/playlists, passo a passo de abertura com arte (§4.1–§4.5), regras permanentes |
| `GUIA_INICIO_RAPIDO.md` | Roadmap de 12 semanas |
| `QUICK_REFERENCE.md` | Uma página para deixar à vista na mesa |

## Fluxo por vídeo

1. Fechar o indicador → `../estrategia/SERIE_INDICADORES.md` + `recursos/RITUAIS_INDICADORES_FUNDAMENTALISTAS.md`
2. Escrever `VIDEOS/IND-*/ROTEIRO.md` no formato de 2 colunas (skill `roteiro-video`) · medir com `py ../../tools/count_indicator_words.py`
3. `CHECKLIST.md` (gravação) e `NOTAS_EDICAO.md` (só o específico — o geral está em `GUIA_EDICAO.md`)
4. Metadados → `../estrategia/SEO_E_METADADOS.md` (skill `metadados-youtube`)
5. Fechar o pacote de publicação → `VIDEOS/IND-*/PUBLICACAO.md` (export, legenda, sessão/playlist, gates)
6. Publicar → registrar no `../VIDEOS/BACKLOG_INDICADORES.md` → medir em 24h com `../estrategia/KPIS.md`

## Ferramentas em uso

OBS Studio (gravação) · Audacity (áudio) · Nightcafe (imagens) · montagem: **Shotcut** na série
(`.mlt`) e **CapCut** no `GUIA_EDICAO.md` §4 — divergência doc × prática registrada em D37, a
resolver. Prioridade para o que é gratuito — ver `../../produto/PERFIL_CRIADOR.md`.

> Em divergência entre este diretório e `../estrategia/`, vale o que está em `../estrategia/`.
> O `GUIA_CRIACAO_CANAL_COMPLETO.md` (v1, 24/06/2026) foi excluído em 2026-12-20 e substituído por
> `GUIA_CRIACAO_CANAL.md` (D37). Se algum documento antigo apontar para ele, o alvo é o novo guia.
