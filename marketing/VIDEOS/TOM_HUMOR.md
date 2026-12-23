# TOM HUMOR — Série dos Indicadores

Regra de tom de todos os roteiros da série (T2, F3 e próximas). Vale para narração,
lettering e exemplos.

## Ideia-mestre

**Eu não sou economista.** Não devo nada a jargão — isso é vantagem: explico o indicador
sem tradutor, com exemplo de rua. A autodeclaração pode aparecer no gancho ou no fecho
(variantes abaixo), nunca como desculpa: é o crédito do método.

## Formato fixo dos blocos

Cada roteiro abre os blocos com uma linha de tom ANTES da tabela `| Áudio | Vídeo |`:

| Bloco | Abertura | Estilo escolhido (canônico da série) |
|---|---|---|
| **B1 — Gancho** | Já tem frase de pergunta | autodeclaração é opcional aqui |
| **B2 — Ficha técnica** | "Vamos abrir o capô desse índice." | capô aberto / puxar a capivara |
| **B3 — Quando funciona** | "Quando ele funciona:" + estilo escolhido | `- exemplos absurdos` |
| **B4 — Quando falha** | "Quando ele engana." + estilo escolhido | `- o que ninguém te conta:` |
| **B5 — Aviso e fecho** | Disclaimer (cartela obrigatória; frase opcional) | ver menu |

O estilo escolhido entra como bullet único no roteiro. As demais opções ficam SÓ neste
arquivo — o roteiro não replica o menu.

## B1 — Gancho: autodeclaração ("não sou economista")

- "Eu não sou economista. Então vou te explicar um indicador financeiro como se fosse o motor da minha moto."
- "Nenhum economista vai aprovar os exemplos deste vídeo. O indicador vai."
- "Eu não sei o que é 'côncavo' em economia. Mas sei quando meu fôlego acabou — é isso que esse indicador mede."
- "Montaram esse indicador em 1978 com a sofisticação de um medidor de pneu. E ele ainda derruba muito 'especialista'."
- "Não sou economista, sou pior: sou curioso."

## B2 — Ficha: metáfora de abertura

- Investigação: "Vamos abrir o capô desse índice."
- Investigação: "Levantando a tampa do baú."
- Investigação: "Tirando a tampa deste remédio."
- Investigação: "Puxando o fio pra ver onde dá."
- Mistério: "Espiando dentro da caixa-preta."
- Mistério: "Vamos abrir o compartimento secreto."
- Mistério: "Olhando o que tem atrás da cortina."
- Mistério: "O que será que tem atrás do palco?"
- Coloquial: "Puxa a capivara pra fora desse mato."
- Coloquial: "Seguindo o rastro."
- Coloquial: "Vamos desenrolar esse novelo."
- Coloquial: "Dando uma espiada por baixo do pano."
- Coloquial: "Abrindo o jogo."
- Coloquial: "Colocando as cartas na mesa."
- Coloquial: "Dando um jeito de enxergar isso de perto."
- Coloquial: "Olhando com lupa."
- Coloquial: "Desvirando a pedra pra ver o que tem embaixo."
- Coloquial: "Vamos cair dentro desse assunto."
- Saúde: "Como será a saúde desse motor, vamos ver?"
- Saúde: "Vamos dissecar o bicho."
- Saúde: "Passando no raio X."
- Saúde: "Hora de entender os sinais vitais."
- Desmontagem: "Desmontando o brinquedo para ver as engrenagens."
- Desmontagem: "Desmontando o relógio pra ver como funciona."
- Desmontagem: "Tirando cada parafuso..."

## B3 — Quando funciona: estilos de exemplo

Escolhido: **exemplos absurdos**.

Outras opções:
- exemplos realistas
- exemplos descomplicados
- exemplos anti-economês
- exemplos fora da caixa
- exemplos do dia a dia
- exemplos sem maquiagem
- exemplos em linguagem de gente
- exemplos sem jargão
- exemplos que se explicam sozinhos
- exemplos sem necessidade de tradutor
- exemplos de empresários do bairro
- quando dá certo e existe onde você nunca olhou

## B4 — Quando falha: estilos de exemplo

Escolhido: **o que ninguém te conta**.

Outras opções:
- a parte feia que jogam pra debaixo do tapete
- vergonha alheia escondida
- o que fica fora do roteiro
- a letra miúda que ninguém lê
- o que só aparece quando a câmera desliga
- o detalhe que estragaria a propaganda
- o que você descobre tarde demais
- o que ninguém posta no feed
- a verdade que não rende like
- o que a estatística não mostra
- o que o relatório corta na última página
- o tiro que sai por todas as culatas

## B5 — Aviso e fecho

Cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO` é obrigatória em todo vídeo (muda, ~6 s). Frase de
fecho com voz é opcional:

- "Eu não sou economista e este vídeo não recomenda nada. É educação."
- "Capivara não dá conselho financeiro. O indicador também não."
- "Se algum 'especialista' te prometeu certeza com um indicador que tirou da cartola, fecha a carteira e abre o olho."
- "Educação, não recomendação. O resto é conta sua."
- Chamada leve: "No Veredito Invest tem várias versões desse termômetro. Uma delas vai combinar com o seu negócio."

## Regras que o humor não toca

1. **Fatos técnicos intactos**: escala, janelas, mínimo de pregões, plano, zonas de saída —
   conferidos contra `nomesIndicadores.ts` e o backend.
2. **Exemplo absurdo ≠ exemplo falso**: a mecânica do indicador tem que continuar correta
   dentro da piada (o que dispara, o que não dispara).
3. **Nenhum juízo sobre pessoa**: descreve método, nunca caráter (regra do banco de exemplos).
4. Sem "compra/venda" — "favorável/desfavorável". Sem promessa de armadilha no gancho.
5. **Contagem e timing**: `py tools/count_indicator_words.py <ROTEIRO.md>` — banda curta
   140–180 palavras, teto de 130 ppm por bloco. Exemplo novo entra em
   `producao/recursos/BANCO_EXEMPLOS_MICRONEGOCIOS.md` com a letra da categoria.
6. Disclaimer legal completo continua na descrição do YouTube, independentemente do tom.
