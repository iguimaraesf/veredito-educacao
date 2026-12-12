---
name: roteiro-video
description: Escreve ou revisa um roteiro de vídeo do Veredito Invest no formato técnico de 2 colunas, com gancho de 10s, meio problema-solução, CTA e gancho para o próximo vídeo. Use ao criar VIDEOS/NN-NOME/ROTEIRO.md, ao refazer um roteiro existente, ou quando pedirem roteiro, script, gancho, hook ou CTA de vídeo.
---

# Roteiro de vídeo — Veredito Invest

Base: `../../../marketing/tecnicas-cursos/criação-de-conteúdo/08-a-ordem-do-roteiro.md` e `05-estratégias-de-vídeo.md`.

## Antes de escrever

1. Ler `../../../marketing/estrategia/LINHA_EDITORIAL.md` — o que pode e o que não pode ser dito.
2. Identificar a **etapa do funil** (curioso / visitante / lead / cliente / fã) em
   `../../../marketing/estrategia/FUNIL_CONTEUDO.md`. Um vídeo serve uma etapa, não todas.
3. Escolher a **técnica** em `../../../marketing/estrategia/ESTRATEGIA_100_VIDEOS.md` e copiar o template
   correspondente de `../../../marketing/producao/ROTEIROS_PADRAO.md`.
4. Conferir o gancho contra `../../../pesquisa/concorrentes/README.md` — se ele soa como um
   arquivo marcado ❌, refazer.

## Estrutura obrigatória

| Parte | Tempo | Função |
|---|---|---|
| **Gancho** | 0–10 s | Prender. Dizer o que a pessoa vai encontrar. Decide se ela fica |
| **Meio** | 60–75% | Problema → clímax → solução. Conceito curto, demonstração, exemplo |
| **CTA** | ~15 s | Uma ação clara |
| **Gancho do próximo** | ~10 s | Ponto alto do vídeo seguinte, para maratonar |

> **Exceção — vídeo de indicador (`VIDEOS/IND-*`):** a estrutura é o **ritual de 9 blocos** de
> `../../../marketing/estrategia/SERIE_INDICADORES.md` §6, e o último bloco **não promete o
> próximo vídeo**: nomeia indicadores irmãos. Motivo e regra em `../../../docs/DECISOES.md` D32.
> O formato de 2 colunas abaixo continua o mesmo.

Uma seção = uma função. Se um bloco carrega mais de uma mensagem, quebre — a aula 06
dos multiplicadores é explícita: estimar tempo **por atividade**, porque no todo
sempre se subestima.

## Formato: roteiro técnico de 2 colunas

```markdown
### Bloco N — Nome (tempo)
**Função:** uma frase.

| Áudio | Vídeo |
|---|---|
| "Fala literal, do jeito que sai da boca." | Plano americano. Lettering "TEXTO" entrando por baixo. |

**Tempo de cena:** 12 s
**Descrição:** enquadramento, fundo, lettering, b-roll, corte.
**Direção:** o que fazer com a voz, pausa, ênfase.
**Takes:** quantos gravar.
```

Depois das tabelas, incluir **"Texto corrido para decorar"** — só as falas, em
sequência, para leitura antes de gravar. Ivan grava falando, não lendo.

## Calibração de fala (medir antes de fechar)

1. Escrever as falas de **cada bloco** e contar as palavras (só a coluna Áudio).
2. Converter a **150 palavras por minuto** e comparar com o **tempo nominal do bloco**. Registrar a
   tabela no roteiro (seção *Timing*).
3. Banda da série dos indicadores: **720–790 palavras** de texto corrido (≈ 4:48–5:16).
4. Bloco acima do nominal fecha com **uma linha que só o lettering diz** (cartela existe, fala sai),
   e a ordem de corte é declarada no roteiro. O que nunca sai é a **função** do bloco.
5. Só depois de todos os blocos medidos escrever o texto corrido. Medir só o total no fim descobre o
   estouro tarde demais.

## Comparação dentro do bloco de exemplo (`IND-*`)

- Os dois casos comparados são **dois negócios diferentes com o mesmo ponto de partida** — mesma
  máquina/cozinha, mesmo capital, mesma venda, mesmos custos de operar. Muda só a **gestão**.
- **Não comparar o mesmo negócio em dois anos:** aí a variável passa a ser o **ano** e o indicador
  sai medindo calendário.
- **Mudança de preço de mercado** (commodity, fornecedor, concorrente que chega) não entra no exemplo:
  vai para o bloco "quando engana", falada como mercado.
- O caso desfavorável admite **duas leituras** na fala: um ano ruim **ou** donos ainda aprendendo o
  negócio. O indicador não distingue as duas — dizer isso, em vez de fingir que distingue.
- Cartelas do bloco: `MESMA MÁQUINA · MESMO CAPITAL` / `MESMA VENDA · MESMO PREÇO` (a igualdade dos
  dois) e `MEDE O RETORNO · NÃO O MOTIVO` / `MEDE A FATIA · NÃO O MOTIVO` (o fecho). Nenhum dos lados
  recebe juízo na tela.
- No bloco "como ler", **definir par**: pares não são concorrentes — são empresas parecidas, de
  estrutura de custo parecida (cartela `PARES ≠ CONCORRENTES`).
- Registrar o exemplo consumido em `../../../marketing/producao/recursos/BANCO_EXEMPLOS_MICRONEGOCIOS.md` §4.

## Regras invioláveis

- Nunca "compra"/"venda" → **favorável/desfavorável**.
- Nunca prometer retorno, prever preço ou citar ativo como oportunidade.
- Nunca clickbait: o gancho tem que ser cumprido pelo conteúdo.
- Crítica à técnica, nunca à pessoa.
- Disclaimer de não-recomendação em todo vídeo.
- Menção ao app no máximo uma vez, como referência — não como oferta.

## Ao terminar

- Gerar/atualizar `CHECKLIST.md` e `NOTAS_EDICAO.md` na mesma pasta.
- Gerar o bloco de metadados com a skill `metadados-youtube`.
- Conferir que o gancho final aponta para um vídeo que existe no backlog (**trilhas A/B**). Nos
  vídeos `IND-*`, conferir que os **irmãos nomeados existem** no `BACKLOG_INDICADORES.md`.
- Aplicar o teste de 3 perguntas de `../../../marketing/estrategia/LINHA_EDITORIAL.md`.
