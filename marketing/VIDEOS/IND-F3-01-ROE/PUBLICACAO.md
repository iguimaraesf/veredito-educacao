# PACOTE DE PUBLICAÇÃO — IND-F3-01 · ROE

**Status: editado (1:48), a publicar.** Primeiro vídeo da Série dos Indicadores e primeiro da
sessão **Escolha de Carteira — fundamentalistas** (ver `../../producao/GUIA_CRIACAO_CANAL.md`).

| Campo | Valor |
|---|---|
| Projeto final | **`tratamento/IND-F3-01-ROE.mlt`** (Shotcut 26.9.27, tractor 1:48,200) — é dele que o export saiu (save 20/12 00:21 → export 00:26). Mídia resolve: `fundo - Convertido.mp4` (V1), `20261219_100247 - Convertido.mp4` (V2, relativo à pasta `tratamento/`), `musica/bensound-dawnofchange.mp3`, 16 PNGs em `overlays/` + `veredito_logo.svg` (cartela/logo do final), legendas em faixa + queimar no Output |
| Export | **`bruto/IND-F3-01-ROE.mp4`** — 1080×1920 (9:16 vertical) · 30 fps · H.264 + AAC · 108,2 s · já contém faixa de legenda `mov_text` (102,5 s) embutida |
| Duração final | **1:48** — dentro da tolerância 1:40–2:05 do formato 2 min (D36) |
| Legendas | embutidas no mlt (50 cues, fim 1:42,560) — queimadas na imagem + faixa `mov_text` no export; `.srt` derivado em `tratamento/legendas.srt` (tool `tools/export_mlt_srt.py`). O antigo `legendas.srt` de 42 cues (pasta obsoleta, excluída em 20/12/2026) **não** é o texto que está no ar |
| Cartelas | 16 dos 21 PNGs em `overlays/` entram no corte (`01-gancho` … `20-educacao`; sobram 02-ficha, 08-catarina, 10-bruno, 19-emprestado, 21-logo) + `../veredito_logo.svg` como fecho — todos referidos pelo mlt de `tratamento/` |
| música | `musica/bensound-dawnofchange.mp3` — atribuição exata (de `musica/dawn of change.md`): **Music by Bensound.com/free-music-for-videos, licença BAH3E8FZTRONT3UX, artista Roman Senyk** |

> Não existe `tratamento/IND-F3-01-ROE.mp4`. O export final está em `bruto/IND-F3-01-ROE.mp4`.
> A pasta `../IND-F3-01-ROE-projeto-montado/` (Reparado.mlt, Shotcut 26.11.15 + `legendas.srt` de
> 42 cues) era versão intermediária **abandonada** — **excluída em 20/12/2026**; o que restava de
> válido (frases fora do corte, música, estrutura do final) está no `LEIA-ME.md` desta pasta. O
> canônico é `tratamento/IND-F3-01-ROE.mlt` (remontado na noite de 19/12; save 00:21, export 00:26).

> **⚠ QA das legendas queimadas (bloqueia a publicação):** as cues do mlt têm 3 problemas —
> cue 14 "**Veridito** Invest" (0:21,9–0:23,5, marca com erro), cues 33–35 "O ROE mede o
> retorno / motivo desse retorno vai se **tornar notícias**" (1:01,6–1:08,6; o roteiro diz
> "pode estar nas notícias" e a frase completa ficou de fora do corte — ver `LEIA-ME.md` desta
> pasta) e cue 38 "pegou **a** emprestado" (1:13,6–1:15,0, gramática no limite, conferir no
> áudio). Estão queimadas na imagem e na faixa `mov_text` do bruto atual.
> **Decidido em 20/12/2026: corrigir e reexportar.** Como: (1) no painel de Legendas do Shotcut,
> cue 14 → "Veredito Invest."; (2) ouvir 1:01–1:08 e reescrever as cues 33–35 com o que foi
> dito de fato (se a frase estiver truncada no corte, ver a opção no `LEIA-ME.md`); (3) cue 38
> → conferir no áudio (provável "pegou emprestado"). Depois: exportar sobre
> `bruto/IND-F3-01-ROE.mp4` (1080×1920, 30 fps, H.264+AAC, queimar legendas no Output),
> regenerar `tratamento/legendas.srt` (`py tools/export_mlt_srt.py`) e reconfirmar: 50 cues,
> fim 1:42,560, "Veredito" em 0:21,9.

---

## Metadados para o YouTube

**Título (51 car.):** `ROE: quanto o seu dinheiro rendeu dentro do negócio`

**Thumbnail:** candidata existente — `tratamento/capa_roe.jpg` (1008×1792, 9:16 exato):
ilustração de moedas (uma solta + pilha alta), título **Retorno Sobre Patrimônio Líquido** em
branco no canto superior, fundo azul-marinho com marca d'água do logo Veredito. Sem rosto, sem
fórmula, sem texto de descarga na arte.

Ajustes antes de subir:

- ampliar para **2160×3840** (mínimo aceito: 640 px de altura; JPG ou PNG até 50 MB);
- o título já está na terça superior (área 2:3 de destaque), então a arte sobrevive ao recorte —
  mas conferir que o texto não é cortado pelo título do Short exibido embaixo;
- **decidir se a capa carrega uma linha de descargo** (ex.: "conteúdo educacional — não é
  recomendação de investimento") ou se o descargo fica só na descrição + cartela final do vídeo.
  Hoje a arte não tem;
- **conformar com o layout da família Rentabilidade** (`SERIE_INDICADORES.md` §8: azul #2563eb +
  ouro #D4AF37, nome do indicador ao centro) — ou aceitar a capa atual como exceção do vídeo 1.
  O azul do fundo da capa é marinho, não o #2563eb.

> Capa custom de Short está aberta a **todas** as contas verificadas desde 23/11/2026 (antes era
> só canal no Programa de Parcerias). Verificação = confirmar número de telefone em Studio →
> Configurações → Canal → **Elegibilidade de recursos**. Sem isso só dá para escolher um quadro
> sugerido do próprio vídeo.
>
> O arquivo é 9:16 com 1:48 → o YouTube classifica como **Short** (vídeos verticais até 3 min
> desde 15/10/2024). Isso não impede a sessão: Short entra em playlist normalmente. O que muda é
> o lugar de descoberta — a capa não aparece no feed de Shorts, aparece na busca, na aba Shorts do
> canal e nas superfícies de navegação, por isso a capa vertical importa.

**Categoria:** Educação · **Público:** não é conteúdo para crianças

**Descrição** (timestamps conferidos contra o corte final, 1:48):

```
O que o ROE mede, pela conta que dá pra fazer de cabeça: lucro do ano dividido pelo patrimônio líquido — o dinheiro dos donos que está na empresa.

Dois negócios com a mesma máquina e o mesmo capital, e o caso em que o número sobe enquanto o lucro cai.

00:00 A pergunta
00:09 Ficha e a conta
00:36 Catarina 35% × Bruno 5%
01:08 Quando o número sobe e o lucro cai
01:42 Educação · Não recomendação

Conteúdo educacional. Não sou analista CNPI e não faço recomendação de compra ou venda. O Veredito Invest é uma calculadora de indicadores técnicos e fundamentalistas de mercado — não constitui recomendação de investimento nem aconselhamento financeiro. Os números do exemplo são de um negócio inventado para ensinar: não são projeção nem simulação para o seu caso.

Assista na sessão Escolha de Carteira: [link da playlist]

#ROE #retornosobrepatrimonioliquido #indicadoresfundamentalistas #educacaofinanceira
```

> O parágrafo do disclaimer usa a descarga oficial do produto
> (`veredito-front/src/lib/produto/definicaoOficial.ts` — `DESCARGA_OFICIAL`), a mesma frase das
> telas do app. Não reescrevê-la à mão em cada vídeo: copiar daqui.

**Tags (campo oculto, ≤500 car.):**
`ROE, o que é ROE, retorno sobre patrimonio liquido, indicador fundamentalista, rentabilidade de empresa, como avaliar uma empresa, indicadores fundamentalistas explicados, educacao financeira, veredito invest`

**Legendas:** o export já traz a faixa `mov_text` (50 cues do mlt) embutida. Para a faixa pt-BR
editável no YouTube, subir `tratamento/legendas.srt` (50 cues, fim 1:42,560 — gerado do mlt com
`py tools/export_mlt_srt.py`) **após** corrigir os 3 problemas listados no topo (cue 14 "Veridito",
cues 33–35 "tornar notícias", cue 38 "a emprestado") e reexportar; o `.srt` é derivado, reexportá-lo
junto com qualquer edição das legendas no Shotcut (o antigo srt de 42 cues, da pasta obsoleta
excluída, não corresponde ao texto em tela). As legendas queimadas garantem leitura sem som; a
faixa serve à busca.

**Tela final:** card da playlist **Escolha de Carteira** + vídeo seguinte da sessão quando
existir. Sem cliffhanger falado — nesta série a continuidade é a previsibilidade do formato
(`SERIE_INDICADORES.md` §2).

**Comentário fixado (opcional):** só pergunta que convida a usar o indicador ("qual número alto
de ROE você já viu e não sabia o que significava?"). Nunca afirmação sobre ativo, nunca link de
oferta.

---

## Gates antes de apertar "Publicar"

- [ ] Teste das 4 perguntas (`../../estrategia/LINHA_EDITORIAL.md` §5) — resposta das 4 lida em voz alta
- [ ] Disclaimer na descrição **e** cartela `EDUCAÇÃO · NÃO RECOMENDAÇÃO` no vídeo (1:42–1:45)
- [ ] Nenhuma palavra "compra"/"venda" em título, descrição, thumbnail ou comentário fixado
- [ ] Nenhuma promessa de retorno, nenhum ativo real, nenhum preço
- [ ] Ficha conferida contra o app (✅ 20/12/2026): nome `Retorno sobre Patrimônio Líquido (ROE)`
      (`nomesIndicadores.ts`), família **Rentabilidade**, plano **Básico**
- [ ] Contagem de palavras: `py tools/count_indicator_words.py marketing/VIDEOS/IND-F3-01-ROE/ROTEIRO.md`
      → 165 palavras, banda 140–180 ✅ (24/12/2026, após a revisão do roteiro)
- [ ] Playlist do vídeo: **Escolha de Carteira — fundamentalistas** (criar antes, ver o guia do canal)
- [ ] Atribuição da música BenSound na descrição

## Depois de publicar (24 h, em `../../estrategia/KPIS.md`)

Registrar no `../BACKLOG_INDICADORES.md`: status da linha 1 → **publicado (AAAA-MM-DD)** + link.
Medir: retenção aos 30 s · retenção no bloco do exemplo · vídeos por sessão na playlist ·
busca por "ROE". Não medir lucro/retorno de quem assistiu.
