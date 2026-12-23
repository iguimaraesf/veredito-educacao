# Checklist — IND-T2-03 · RSI Estocástico

## Visão geral
- [ ] Revisar estrutura de 5 blocos (B1–B5) com 2 min vertical
- [ ] Verificar contagem de palavras: TOTAL ≤ 180 (banda 140–180)
- [ ] Confirmar ppm por bloco: todos ≤ 130 ppm (teto)
- [ ] Validar timed table contra contagem final (120 ppm derivado)
- [ ] Conferir silence obrigatório: 2-3 s após cada número
- [ ] Verificar letterings numéricos: máximo 2 por bloco (B3/B4)

## Bloco a bloco

### B1 — GANCHO (0:00 – 0:15)
- [ ] Lettering `RSI ESTOCÁSTICO` no início
- [ ] Áudio: gancho filosófico sobre "dar zoom para sentir o cansaço"
- [ ] Pausa 3 s após lettering
- [ ] Card-ficha padrão (2 min vertical)

### B2 — FICHA (0:15 – 0:45)
- [ ] Infográfico `0,20 / 0,80` — piso/teto do último ciclo
- [ ] Lettering `NÃO MEDE O NEGÓCIO`
- [ ] Pausa 3 s após lettering
- [ ] Verificar que não há menção a `compra`/`venda`

### B3 — QUANDO FUNCIONA (0:45 – 1:15)
- [ ] Exemplo único micro-negócio: barbeiro na garagem (D) / capinha no metrô (A)
- [ ] Letterings numéricos: no máximo 2 simultâneos
  - [ ] `3 dias cheios, 3 vazios → virada no dia 3`
  - [ ] `Clássico só no dia 4`
  - [ ] `5 → 20 unidades em 3 dias`
  - [ ] `Só um dia, não tendência`
- [ ] Infográfico `0,20 / 0,80` — duas linhas horizontais
- [ ] Silêncio 2-3 s após cada número

### B4 — QUANDO FALHA (1:15 – 1:45)
- [ ] Exemplo único micro-negócio (diferente de B3)
- [ ] Letterings numéricos: no máximo 2 simultâneos
  - [ ] `0,90 no dia seguinte`
  - [ ] `Só um dia, não tendência`
  - [ ] `Sinais falsos`
- [ ] Infográfico `0,90` — marca um pico que não vira tendência
- [ ] Silêncio 2-3 s após cada número

### B5 — ENCERRAMENTO (1:45 – 2:00)
- [ ] Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO`
- [ ] Placa `Veredito Invest`
- [ ] Fade out trilha

## Pós-produção

- [ ] Revisar áudio contra timing table
- [ ] Conferir letterings em 125% zoom (legibilidade)
- [ ] Exportar em formato vertical 2 min
- [ ] Inserir em biblioteca de vídeos com tags: `RSI`, `estocástico`, `Osciladores`
- [ ] Atualizar BANCO_EXEMPLOS_MICRONEGOCIOS.md com exemplo usado

## Conferências finais

- [ ] `tsc --noEmit` sem erros
- [ ] Lint passing
- [ ] Testes de contagem de palavras passando (tools/count_indicator_words.py)
- [ ] Verificar se há mudanças não-commitadas em git (all changes belong to user)
