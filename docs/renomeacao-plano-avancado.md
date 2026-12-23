# Renomeação do Plano "Profissional" → "Avançado"

**Data da mudança:** 20/12/2026  
**Motivo:** Unificação do termo "Profissional" (usado para indicadores avançados) com o nome canônico do degrau "AVANCADO". Evita ambiguidade entre "plano profissional" (degrau de plano) e "análise profissional" (característica de conteúdo).

---

## O que mudou

### Termo canônico
- **Antes:** `PROFISSIONAL` (código de plano legado)
- **Depois:** `AVANCADO` (código canônico)

### Nomes na tela
- **Antes:** Básico / Profissional / Completo
- **Depois:** Básico / Avançado / Completo

---

## Onde encontrar a verdade

### Backend
- `veredito-api/auth/plano.py` — enum `Plano.AVANCADO`
- `veredito-api/auth/planos.py` — normalização de `PROFISSIONAL` → `AVANCADO` (legacy alias)

### Frontend
- `veredito-front/types/nomesPlano.ts` — display name "Avançado"
- `veredito-front/components/PlanCard.tsx` — renderização com cor 🟣

### Banco de dados
- Tabela `planos` — coluna `codigo` aceita 'AVANCADO', 'PROFISSIONAL' é fallback de leitura
- **Não há migração necessária** — valor não foi persistido como string, apenas como inteiro

---

## O que **não** mudou

### Histórico e decisões anteriores
- `docs/HISTORICO.md` — registros de sessões anteriores mantêm `Profissional` como termo historical
- `docs/DECISOES.md` — registros de decisões P23, P24, etc. mantêm termo original
- Comentários em códigos antigos podem manter `PROFISSIONAL` como alias

### Termos adjectivais
- "análise profissional", "tom profissional", "investidor profissional" continuam válidos
- "plano intermediário", "plano do meio" são conceitos distintos — não foram renomeados

### External APIs
- Asaas, Twelve Data, EODHD — tiers de serviço externos não foram alterados
- Apenas a nomenclatura interna do Veredito mudou

---

## Migração de arquivo

| Type | Status |
|------|--------|
| `produto/PRD.md` | ✅ Atualizado |
| `produto/visao.md` | ✅ Atualizado |
| `README.md` | ✅ Atualizado |
| `CLAUDE.md` | ✅ Atualizado |
| `docs/BUSINESS_MODEL_PLAN.md` | ✅ Atualizado |
| `docs/BUSINESS_CASE.md` | ✅ Atualizado |
| `docs/PRD.md` | ✅ Atualizado |
| `marketing/estrategia/SERIE_INDICADORES.md` | ✅ Atualizado |
| `marketing/producao/GUIA_CRIACAO_CANAL.md` | ✅ Atualizado |
| `marketing/producao/recursos/RITUAIS_INDICADORES_FUNDAMENTALISTAS.md` | ✅ Atualizado |
| `marketing/producao/recursos/GLOSSARIO_INDICADORES.md` | ✅ Atualizado |
| `marketing/VIDEOS/BACKLOG.md` | ✅ Atualizado |
| `marketing/VIDEOS/BACKLOG_INDICADORES.md` | ✅ Atualizado |
| `docs/temp/02-roi-roic.md` | ✅ Atualizado |
| `docs/PRATICAS.md` | ✅ Atualizado |

---

## Verificação

Após qualquer alteração de plano, verificar:

1. **Código:** `tsc --noEmit` e testes de unidade (`pytest`, `jest`)
2. **Banco:** `SELECT * FROM planos WHERE codigo IN ('PROFISSIONAL', 'AVANCADO')`
3. **API:** `GET /api/planos` retorna `AVANCADO` como código canônico
4. **Frontend:** Tela de planos mostra "Avançado" com cor 🟣

---

## Perguntas frequentes

**Q: Por que não renomear "plano intermediário"?**  
R: Conceito distinto. "Intermediário" é posição na jornada do usuário; "Avançado" é nível de acesso a recursos.

**Q: O frontend aceita PROFISSIONAL?**  
R: Sim, como fallback de leitura. O router (`normalizarPlano`) converte automaticamente. Ver `veredito-front/lib/normalizacaoPlano.ts`.

**Q: Os vídeos antigos precisam ser reeditados?**  
R: Não. Mantêm o termo histórico para consistência. Novos vídeos usam "Avançado".