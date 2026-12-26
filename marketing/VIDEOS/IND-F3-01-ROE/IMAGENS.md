# Imagens do Vídeo — IND-F3-01 ROE

Forma 2 minutos (feed vertical). Versão 5 min com 9 blocos foi arquivada em `_arquivo/ROTEIRO_v2_5min.md`.

## Prompt Base

Ver `../../estrategia/PROMPT_BASE_NIGHTCAFE.md`.

---

## Tabela de Imagens

| Arquivo | Descrição | Bloco do roteiro |
|---------|-----------|------------------|
| `card-ficha-branco.png` | Cartão colecionável em branco com borda dourada, título vazio | **B2** — Ficha e B3 |
| `selo-livro.png` | Selo redondo com livro aberto e linhas de texto | **B2** — Ficha (patrimônio líquido) |
| `placas-iguais.png` | Placas idênticas com 3 ✔ e 3 ✘ | **B2** — Ficha (serve / não serve) |
| `bancada-impressora-catarina.png` | Bancada vista de cima, lado Catarina (✔) e lado Bruno (falha) | **B3** — Exemplo (comparação) |

> **Nota:** O 2 min **não usa** B-roll de impressora 3D, nem barra de tendência, nem alavanca.
> O lettering sobrevive sem esses elementos. O exemplo físico (bolo de pote) virá para
> **Margem Operacional** (2 min).

---

## Mapeamento por bloco (versão 2 min)

```
B1  →  câmera + lettering `ROE` (sem imagem adicional)
B2  →  card-ficha-branco.png → selo-livro.png → placas-iguais.png
B3  →  lettering numérico sobreposto (CATARINA · 1.400 ÷ 4.000 = 35%, etc.)
B4  →  mesmo lettering, estado "armadilha" (CATARINA: 4.000 → 1.000)
B5  →  lettering fixo `EDUCAÇGIÃO · NÃO RECOMENDAÇÃO` (sem imagem)
```

---

## Limpeza pós-processamento

```bash
cd marketing/VIDEOS/IND-F3-01-ROE/data
# Manter apenas PNGs; JPGs e CSV já foram removidos

## Overlays (skill atual)

| Arquivo | Descrição | Bloco do roteiro |
|---------|-----------|------------------|
| `ficha.png` | Ficha do indicador ROE (2 colunas) | **B2** |
| `lettering-roe.png` | Lettering do indicador ROE | **B1, B2** |
| `escala-roe.png` | Escala do indicador ROE | **B3** |

```bash
cd marketing/VIDEOS/IND-F3-01-ROE/data
# Manter apenas PNGs; JPGs e CSV já foram removidos
```