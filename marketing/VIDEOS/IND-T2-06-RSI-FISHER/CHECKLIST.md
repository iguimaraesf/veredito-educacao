# Checklist — IND-T2-06 · Fisher Transform

## Visão geral
- [ ] Revisar estrutura de 5 blocos (B1–B5) com 2 min vertical
- [ ] Verificar contagem de palavras: TOTAL ≤ 180 (banda 140–180)
- [ ] Confirmar ppm por bloco: todos ≤ 130 ppm (teto)
- [ ] Validar timed table contra contagem final (120 ppm derivado)
- [ ] Conferir silence obrigatório: 2-3 s após cada número
- [ ] Verificar letterings numéricos: máximo 2 por bloco (B3/B4)

## Bloco a bloco

### B1 — GANCHO (0:00 – 0:15)
- [ ] Lettering `FISHER` no início
- [ ] Áudio: gancho filosófico sobre "indicator sem 30 nem 70"
- [ ] Pausa 3 s após lettering
- [ ] Card-ficha padrão (2 min vertical)

### B2 — FICHA (0:15 – 0:45)
- [ ] Infográfico `-4 / +4` — eixo sem teto fixo
- [ ] Lettering `NÃO MEDE O NEGÓCIO`
- [ ] Pausa 3 s após lettering
- [ ] Verificar que não há menção a `compra`/`venda`

### B3 — QUANDO FUNCIONA (0:45 – 1:15)
- [ ] Exemplo único micro-negócio: passeador de cachorro
- [ ] Letterings numéricos: no máximo 2 simultâneos
  - [ ] `2 dias vazios, 3 cheios`
  - [ ] `Dia 2: primeira inflexão`
  - [ ] `Confirmado dia 3`
  - [ ] `Cada virada curta importa`
- [ ] Infográfico `Eixo -4 a +4` — linhas tracejadas, linha esticando
- [ ] Silêncio 2-3 s após cada número

### B4 — QUANDO FALHA (1:15 – 1:45)
- [ ] Exemplo único micro-negócio (diferente de B3)
- [ ] Letterings numéricos: no máximo 2 simultâneos
  - [ ] `21 pregões de histórico`
  - [ ] `Sábado de reserva`
  - [ ] `Sinal falso: data conhecida`
  - [ ] `Em movimento lateral, sinal a cada 1-2 dias`
- [ ] Infográfico `21 PREGÕES` — marca falta de histórico
- [ ] Silêncio 2-3 s após cada número

### B5 — ENCERRAMENTO (1:45 – 2:00)
- [ ] Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO`
- [ ] Placa `Veredito Invest`
- [ ] Fade out trilha

## Pós-produção

- [ ] Revisar áudio contra timing table
- [ ] Conferir letterings em 125% zoom (legibilidade)
- [ ] Exportar em formato vertical 2 min
- [ ] Inserir em biblioteca de vídeos com tags: `RSI`, `Fisher`, `Osciladores`, `Transform`
- [ ] Atualizar BANCO_EXEMPLOS_MICRONEGOCIOS.md com exemplo usado

## Conferências finais

- [ ] `tsc --noEmit` sem erros
- [ ] Lint passing
- [ ] Testes de contagem de palavras passando (tools/count_indicator_words.py)
- [ ] Verificar se há mudanças não-commitadas em git (all changes belong to user)
