# Skill: Imagens NightCafe Studio

## Propósito

Processar exportações do NightCafe Studio para uso em roteiros de vídeo da Série dos Indicadores.

Converte `data.csv` em:
1. Tabela markdown (`IMAGENS.md`) com mapeamento imagem × bloco do roteiro
2. Arquivos de imagem `.png` com nomes descritivos em kebab-case

**O `data.csv` e os `.jpg` originais são descartados após a conversão.**

---

## Workflow

```
1. Gerar imagens no NightCafe (prompt base em PROMPT_BASE_NIGHTCAFE.md)
2. Exportar data.csv + images
3. Colocar data.csv na pasta data/ do vídeo
4. Copiar imagens .jpg para data/
5. Renomear imagens com nomes descritivos
6. Criar IMAGENS.md no nível do vídeo (não dentro de data/)
7. Adicionar coluna "Imagem" em cada bloco do ROTEIRO.md
8. git add data/*.png IMAGENS.md
9. Limpar: rm data.csv, rm data/*.jpg
```

---

## Prompt Base

Ver `marketing/estrategia/PROMPT_BASE_NIGHTCAFE.md`.

```
minimalist flat cartoon illustration, thick uniform navy outlines (#1F2A37), flat solid fills, no gradients, no texture, single flat offset shadow, limited palette of five colors max (off-white #F5F3EE, navy #1F2A37, gold #D4AF37, blue #2563EB, warm grey #D8D5CE), simple geometric shapes with rounded corners, one clear focal object, generous empty space, centered composition, 4:5 portrait, no text.
```

---

## Convenção de nomes

| Regra | Exemplo | Motivo |
|-------|---------|--------|
| kebab-case, tudo minúsculo | `card-ficha-branco.png` | Legível em qualquer SO |
| Descreve o que aparece na imagem | `moeda-trapando.png` | Localiza a cena sem abrir o arquivo |
| 1 arquivo = 1 conceito | `alavanca-pesar.png` | Não usar `image01.png` |
| Sufixo `.png` (converter de `.jpg`) | `barra-tendencia.png` | Permite versionar no GitHub |

---

## Regras editoriais que este checklist cobra

**Fonte canônica:** `marketing/estrategia/SERIE_INDICADORES.md` §6.1 (termos que não entram na
fala) e §6.2 (postura editorial). Decisão registrada em `DECISOES.md` D35 (12/12/2026).

Esta skill **não duplica** a tabela — ela é o lugar onde a tabela vira conferência prática, porque
é aqui que o roteiro fecha com as imagens. Se a tabela mudar, mude na série e não aqui.

| Conferência | O que olhar no roteiro escrito |
|---|---|
| Fórmula | `X ÷ Y` aparece **como infográfico** na coluna Vídeo do bloco 3, e a fala traduz |
| Termo técnico do nome | definido em **uma linha** de fala (ex.: patrimônio líquido) |
| Segredos do produto | nenhum dos termos da §6.1 na coluna Áudio: convicção, direção, pares, macro, abstenção, "Lista de Ativos", "irmãos", screener, "número mágico" |
| Régua do bloco 6 | só **"abaixo / mediana / acima"** — e isso é o que `barra-tendencia.png` sustenta visualmente |
| Contagem de fala | **520–640 palavras faladas** no total, medida **por bloco** antes de fechar o texto corrido (150 ppm = régua de escrita; ~120 ppm = locução real) |
| Densidade | bloco curto carrega **uma** ideia; a segunda ideia vira cartela de lettering |
| Imagem por bloco | todo bloco declara sua imagem em negrito, e cada arquivo tem bloco atribuído no `IMAGENS.md` |

---

## IMAGENS.md — template

```markdown
# Imagens do Vídeo — {IND-CODE} {INDICADOR}

## Prompt Base

Ver `../../estrategia/PROMPT_BASE_NIGHTCAFE.md`.

---

## Tabela de Imagens

| Arquivo | Descrição | Bloco do roteiro |
|---------|-----------|------------------|
| `arquivo.png` | Descrição visual | **Bn** — Nome do bloco |

---

## Mapeamento por bloco

```
B1  →  arquivo1.png + arquivo2.png
B3  →  arquivo3.png → arquivo4.png
...
```

---

## Limpeza pós-processamento

```bash
cd marketing/VIDEOS/{IND-CODE}/data
rm *.jpg *.csv
```
```

---

## Mapeamento do vídeo ROE (referência para novos vídeos)

| Arquivo | Bloco |
|---------|-------|
| `mao-escolhendo-cartao.png` | B1 |
| `card-ficha-branco.png` | B1, B3 |
| `selo-livro.png` | B3 |
| `placas-iguais.png` | B3 |
| `padrao-diamantes.png` | B4 |
| `impressora-3d.png` | B5 |
| `bancada-impressora-catarina.png` | B5 |
| `barra-tendencia.png` | B6 |
| `alavanca-pesar.png` | B7 |
| `moeda-dobrar.png` | B7 |
| `moeda-trapando.png` | B7 |
| `bloco-diferenca.png` | Suporte |
| `caixa-cash.png` | Suporte |
| `painel-dados.png` | Suporte |
| `engrenagens.png` | Suporte |
| `icones-indicadores.png` | B9 |

---

## Configurando Git para Versionamento

O `.gitignore` na raiz do repo:

```gitignore
*.mp4
*.ogg
*.log
*.csv

# Imagens do NightCafe: versionar apenas os .png renomeados
!marketing/VIDEOS/*/data/*.png
!marketing/VIDEOS/*/IMAGENS.md

# Temporários do NightCafe (originais e exportação): não versionar
marketing/VIDEOS/*/data.csv
marketing/VIDEOS/*/data/*.jpg
```

**Verificar com:**
```bash
git check-ignore -v marketing/VIDEOS/{IND-CODE}/data/{arquivo}.png
# → deve retornar o padrão !marketing/VIDEOS/*/data/*.png
```

---

## Checklist por vídeo

**Imagens**
- [ ] `data.csv` e `data/*.jpg` gerados pelo NightCafe
- [ ] Imagens renomeadas em kebab-case dentro de `data/`
- [ ] `IMAGENS.md` criado no nível do vídeo
- [ ] Coluna "Imagem" adicionada em cada bloco do ROTEIRO.md
- [ ] `git add data/*.png IMAGENS.md` (sem `.jpg`, sem `.csv`)
- [ ] Commit feito
- [ ] `rm data/*.jpg data.csv` (limpeza local)
- [ ] `git status` mostra apenas `.png` e `.md` no staging

**Roteiro (o que a tabela §6.1/§6.2 da série cobra na prática)**
- [ ] Fórmula técnica aparece **na tela** (infográfico), não só falada
- [ ] Fala traduz a fórmula em linguagem do dia a dia
- [ ] Definição de termos técnicos do nome do indicador (ex.: "patrimônio líquido") é falada, não pulada
- [ ] Nenhum uso de **"convicção"**
- [ ] Nenhum uso de **"direção"** (do indicador)
- [ ] Nenhum uso de **"pares"** — régua diz só "abaixo / mediana / acima"
- [ ] Nenhuma menção a **"sem dado ≠ 0"** (abstenção)
- [ ] Nenhuma menção a **macroeconomia**
- [ ] Nenhuma menção a **"Lista de Ativos"** — usar "você escolhe indicadores, ativos se ranqueiam"
- [ ] **"Indicadores complementares"** (não "irmãos")
- [ ] Numeração dos blocos com imagem associada
- [ ] Contagem de fala por bloco antes de fechar: **520–640 palavras** no total

---

## Referências

- `marketing/estrategia/SERIE_INDICADORES.md` §6 — ritual de 9 blocos · §6.1 — termos proibidos · §6.2 — postura editorial
- `marketing/estrategia/PROMPT_BASE_NIGHTCAFE.md` — prompt visual da série
- `docs/DECISOES.md` D35 — por que os termos saíram da fala e por que a calibração mudou
- `docs/SKILL_NIGHTCAFE_IMAGES.md` — este arquivo
