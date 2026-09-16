# Pesquisa — Base de Evidências do Veredito Invest

Esta pasta é o **guia de pesquisa** do projeto. Tudo que entra no plano de aulas, nos
roteiros e no marketing deve poder ser rastreado até um arquivo daqui.

> Regra: **nenhuma afirmação sobre o público entra em documento de estratégia sem
> fonte nesta pasta.** Se não há evidência, marque como hipótese a validar.

---

## Índice por pergunta

| Se você precisa saber… | Abra | Tipo de evidência |
|---|---|---|
| Quem é o público, quais dores/desejos/objeções | `publico/ANALISE_COMPORTAMENTAL_INVESTIDORES.md` | Consolidado (n=17 + podcasts + vídeos) |
| As 4 personas e quanto cada uma pagaria | `publico/ANALISE_COMPORTAMENTAL_INVESTIDORES.md` § Etapa 5 e 12 | Consolidado |
| As palavras exatas que o público usa | `publico/ANALISE_COMPORTAMENTAL_INVESTIDORES.md` § Etapa 4 | Linguagem natural |
| Respostas cruas do questionário | `publico/respostas_questionario.json` · `entrevistas/Pesquisa.csv` | Dado bruto |
| **Por que alguém pagaria — e por que cancelou** | `publico/analise-entrevista-keller.md` | Entrevista, 2 pessoas |
| Qual ferramenta o público usa hoje | `publico/analise-entrevista-keller.md` §1 | Status Invest, gratuito |
| Como alunos reais de um curso de bolsa falam entre si | `publico/analise-telegram-giro-alunos.md` | 47.345 msgs, 257 pessoas |
| Dúvidas reais sobre IR de investimentos | `publico/analise-telegram-ir.md` | 20.760 msgs |
| O lado emocional/social de quem estuda bolsa | `publico/analise-telegram-recreio.md` | 84.165 msgs, 3.046 pessoas |
| Como um curso comunica-se oficialmente com alunos | `publico/analise-telegram-mcn1-turma3.md` | Canal broadcast |
| Como uma lista é reaproveitada como funil de vendas | `publico/analise-telegram-mira-no-basico.md` | 1.773 msgs |
| Que ganchos os influenciadores usam (e quais rejeitar) | `concorrentes/README.md` | 17 transcrições |
| Transcrição bruta da entrevista | `entrevistas/` | 2 partes + questionário em CSV |
| O que o app é, faz e promete | `../produto/PRD.md` e `../produto/visao.md` | Fonte de verdade |
| Quem é o criador, na voz dele | `../produto/PERFIL_CRIADOR.md` | Texto original do Ivan |

---

## Estrutura

```
pesquisa/
├── publico/            Análises prontas para uso (leia estas primeiro)
│                       inclui a entrevista Keller — a fonte mais forte da base
├── concorrentes/       17 transcrições de vídeos + mapa de técnicas
├── entrevistas/        Transcrições de podcast/entrevista
└── exports-telegram/   Fonte bruta (HTML do Telegram Desktop) — não editar
```

`exports-telegram/` guarda os HTML originais dos 5 grupos. As conclusões já foram
extraídas para `publico/analise-telegram-*.md`. Só volte ao bruto para citar uma fala
literal ou conferir um número.

---

## O que esta base já responde com segurança

- **Personas e frequência** — Conservador Inseguro (35%), Técnico Autodidata (24%),
  Iniciante Guiado (24%), Empresário Tempo-Limitado (12%). Base n=17.
- **Disposição a pagar existe** — uma das pessoas entrevistadas já assinou análise paga
  (Suno) e outra paga software de IR. O motivo do cancelamento foi **formato**
  (relatório longo demais), não preço.
- **Faixa de renda observada** — R$ 2.824 a R$ 14.120, com corte relevante em
  R$ 7.060 (abaixo tende ao plano básico, acima ao profissional).
- **Dor central** — não é falta de informação, é excesso dela e falta de clareza.
- **Técnicas que geram rejeição** — urgência artificial, promessa de percentual,
  inimigo comum fabricado, prova social inventada.

## O que ainda é hipótese (não use como fato)

- **Quanto** alguém pagaria — ninguém foi perguntado, e nenhuma cobrança foi validada.
- Que o público-alvo aloque mais que ~10% da carteira via app — duas pessoas
  independentes citaram esse teto.
- Tamanho do público que aceita "não recomendo compra/venda" como diferencial.
- Se 15 min/dia é rotina sustentável — inferido das entrevistas, não medido.
- Meta de 30 a 50 entrevistas (`../produto/visao.md`): ainda não atingida.
