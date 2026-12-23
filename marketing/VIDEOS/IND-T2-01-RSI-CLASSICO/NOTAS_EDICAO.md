# Notas de Edição — IND-T2-01 · RSI Clássico

Workflow geral: `../../producao/GUIA_EDICAO.md`. Aqui só o específico deste vídeo.

**Referência de formato:** `../IND-F3-01-ROE/` — **2:00 nominal** (vertical 9:16, 1080×1920), tolerância **1:40–2:05**, silêncio obrigatório após cada número e cartela fixa no final.

Este é o **vídeo-modelo da família RSI** (T2-02 a T2-07 herdam desta pasta a estrutura de lettering, pausas e cartelas).

---

## Montagem

| Bloco | Duração | Origem |
|---|---|---|
| B1 Gancho | 0:00–0:15 | `card-ficha-branco.png` entra por baixo + lettering `RSI CLÁSSICO ou IFR CLÁSSICO` + pausa 3 s |
| B2 Ficha | 0:15–0:45 | **Infográfico** (ficha + escala 0–100 + faixas ≤30 / ≥70) + lettering `NÃO MEDE O NEGÓCIO` |
| B3 Quando funciona | 0:45–1:15 | **Mesma escala 0–100** animada em 2 estados (motoboy 28→32 · quiosque 35→42) |
| B4 Quando falha | 1:15–1:45 | Gráfico ilustrativo genérico (sem ativo real) + cartelas `SUSTO ≠ MUDANÇA`, `MÍN. 15 PREGÕES` |
| B5 Aviso e fecho | 1:45–2:00 | Cartela fixa `EDUCAÇÃO · NÃO RECOMENDAÇÃO` (6 s sem voz) + lettering `1 INDICADOR · 1 PERGUNTA` |

**Total:** 2:00 nominal · **fala derivada ~87 s** · **tela sem voz ~33 s** · **174 palavras** (banda 140–180 ✓)

**Silêncio obrigatório:** após cada número ou cruzamento de zona, **2–3 s de tela sem voz** para o espectador acompanhar a seta.

---

## Os 3 infográficos essenciais

### 1. Ficha (B2)

Formato minimalista (paleta `#2563eb`, `#D4AF37`, `#1F2A37`, `#F5F3EE`):

```
RSI CLÁSSICO
FAMÍLIA: OSCILADORES E MOMENTUM    PLANO: COMPLETO
100 − 100 ÷ (1 + RS)   ·   WILDER · 14 PREGÕES
```

### 2. Escala 0–100 em 2 estados (B3)

Reaproveita o mesmo visual de `escala-rsi.png`, mudando apenas a seta e o selo:

```
FAIXAS:   ≤ 30 EXAUSTÃO     |     ≥ 70 EXCESSO

Estado 1 (motoboy):  28 → 32   ·   SINAL   (saindo de baixo)
Estado 2 (quiosque): 35 → 42   ·   SINAL   (virada após 10 dias planos)
```

> **Atenção:** não usar gráfico de ativo real (nada de `ALZR11` ou `PETR4`). Desenhar uma linha geométrica genérica e limpa, sem ticker, sem datas reais e sem preço.

### 3. Queda que não é tendência (B4)

Dois quadros separados:

```
Quadro 1 (marido de aluguel): sobe → cai abrupto para 30 → plano em 30 por 3 dias
   Cartela: SUSTO ≠ MUDANÇA

Quadro 2 (locadora de kit festa): 60 → 35 → 55 em V
   Cartela: SAZONAL ≠ TENDÊNCIA
   Cartela: MÍN. 15 PREGÕES (14 + 1)
```

---

## Lettering (mínimo)

| Bloco | Lettering |
|---|---|
| B1 | `RSI CLÁSSICO ou IFR CLÁSSICO` (dourado `#D4AF37`, entra por baixo) |
| B2 | `OSCILADORES E MOMENTUM · COMPLETO` (azul `#2563eb`) |
| B2 | `0–100 · WILDER · 14 PREGÕES` (infográfico principal, discreto) |
| B2 | `≤ 30` e `≥ 70` acendem sem leitura numérica |
| B2 | `NÃO MEDE O NEGÓCIO` (lado ✘) |
| B3 | `28 → 32 · SINAL` (azul `#2563eb`) |
| B3 | `35 → 42 · SINAL` (azul `#2563eb`) |
| B4 | `SUSTO ≠ MUDANÇA` (branco/navy) |
| B4 | `SAZONAL ≠ TENDÊNCIA` (cinza) |
| B4 | `MÍN. 15 PREGÕES (14 + 1)` (branco/navy) |
| B5 | `EDUCAÇÃO · NÃO RECOMENDAÇÃO` (fixo, 6 s sem fala) |
| B5 | `1 INDICADOR · 1 PERGUNTA` (fecho) |

⚠️ **Não produzir:** `compra`, `venda`, `direção`, `convicção`, `14.5`, `0.2`, `0.15`, `screener`, `pares`, `sem dado ≠ 0`, `número mágico`, `Lista de Ativos`, código Python, ticker real

---

## Decisões de edição (espelhando o ROE)

1. **Sem código Python na tela.** O corte de 2 min busca simplicidade (princípio §1.2 do guia do canal) e aderência à D35. Os nomes internos da classe (`compra`, `venda`, `direcao`, `conviccao`) não aparecem nem em b-roll.
2. **Sem ativo real.** Evita qualquer leitura de recomendação ou retrospecto de papel específico.
3. **Sem promessa de armadilha no B1.** O risco de permanecer abaixo de 30 só entra no B4.
4. **Fim seco no B5.** Cartela fixa de 6 s sem voz + frase única + logo Veredito Invest (fade no último segundo).
5. **Exemplos de micro-negócio, não de ativo.** Os quatro exemplos (motoboy, quiosque, marido de aluguel, locadora de kit festa) vêm de `../../producao/recursos/BANCO_EXEMPLOS_MICRONEGOCIOS.md` e estão registrados no §4 daquele arquivo — o próximo da família escolhe outro da categoria.
6. **Artes NightCafe (quando gerar):** usar `../../estrategia/PROMPT_BASE_NIGHTCAFE.md` — **sem texto** dentro da imagem gerada; todo lettering entra na edição.

---

## Antes do export

- [ ] Nenhum bloco ultrapassa **130 ppm** (verificado: B1 120 · B2 130 · B3 126 · B4 122 · B5 84)
- [ ] Total na banda do formato curto: **174 palavras** (140–180) ✓
- [ ] Pausas de 2–3 s após cada número e transição de zona
- [ ] Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO` dura 6 s sem fala
- [ ] Nenhum preço de plano em fala ou texto
- [ ] Conferir legendas queimadas (se usar Shotcut, revisar especialmente: `RSI Clássico`, `IFR Clássico`, `Veredito Invest`, `28`, `32`, `35`, `42`, `30`, `60`, `55`, `15`, `favorável`, `desfavorável`)
- [ ] Export 1080×1920, 30 fps, H.264 + AAC
