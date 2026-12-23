# Checklist — IND-T2-07 · QQE

## Visão geral
- [ ] Revisar estrutura de 5 blocos (B1–B5) com 2 min vertical
- [ ] Verificar contagem de palavras: TOTAL ≤ 180 (banda 140–180)
- [ ] Confirmar ppm por bloco: todos ≤ 130 ppm (teto)
- [ ] Validar timed table contra contagem final (120 ppm derivado)
- [ ] Conferir silence obrigatório: 2-3 s após cada número
- [ ] Verificar letterings numéricos: máximo 2 por bloco (B3/B4)

## Bloco a bloco

### B1 — GANCHO (0:00 – 0:15)
- [ ] Lettering `QQE` no início
- [ ] Áudio: gancho filosófico sobre "seguir tendência em vez de caçar repique"
- [ ] Pausa 3 s após lettering
- [ ] Card-ficha padrão (2 min vertical)

### B2 — FICHA (0:15 – 0:45)
- [ ] Infográfico `RSI 14 / bandas 5` — suavização + bandas móveis
- [ ] Lettering `PLANO COMPLETO`
- [ ] Pausa 3 s após lettering
- [ ] Verificar que não há menção a `compra`/`venda`

### B3 — QUANDO FUNCIONA (0:45 – 1:15)
- [ ] Exemplo único micro-negócio: van escolar / locadora de piscina de bolinha
- [ ] Letterings numéricos: no máximo 2 simultâneos
  - [ ] `3 semanas de volta às aulas`
  - [ ] `Clássico no caminho`
  - [ ] `QQE confirmou no dia 12`
  - [ ] `Sinal aguentou até fim do semestre`
- [ ] Infográfico `Bandas móveis` — duas linhas paralelas ao redor do RSI
- [ ] Silêncio 2-3 s após cada número

### B4 — QUANDO FALHA (1:15 – 1:45)
- [ ] Exemplo único micro-negócio (diferente de B3)
- [ ] Letterings numéricos: no máximo 2 simultâneos
  - [ ] `71 pregões de histórico`
  - [ ] `Furou pneu`
  - [ ] `Evento isolado não mexe`
  - [ ] `Em movimento lateral, sinal em rompimento de banda`
- [ ] Infográfico `71 PREGÕES` — marca falta de histórico
- [ ] Silêncio 2-3 s após cada número

### B5 — ENCERRAMENTO (1:45 – 2:00)
- [ ] Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO`
- [ ] Placa `Veredito Invest`
- [ ] Fade out trilha

## Pós-produção

- [ ] Revisar áudio contra timing table
- [ ] Conferir letterings em 125% zoom (legibilidade)
- [ ] Exportar em formato vertical 2 min
- [ ] Inserir em biblioteca de vídeos com tags: `RSI`, `QQE`, `Completo`, `Osciladores`
- [ ] Atualizar BANCO_EXEMPLOS_MICRONEGOCIOS.md com exemplo usado

## Conferências finais

- [ ] `tsc --noEmit` sem erros
- [ ] Lint passing
- [ ] Testes de contagem de palavras passando (tools/count_indicator_words.py)
- [ ] Verificar se há mudanças não-commitadas em git (all changes belong to user)
