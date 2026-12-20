# Skill: Imagens NightCafe Studio

## Propósito

Processar exportações do NightCafe Studio para uso em roteiros de vídeo. Converte `data.csv` em:
1. Tabela markdown (`IMAGENS.md`) com metadados
2. Arquivos de imagem com nomes descritivos

## Uso

```bash
cd marketing/VIDEOS/IND-F3-01-ROE/data
python process_images.py --csv data.csv --output-dir .
```

## Opções

| Opção | Padrão | Descrição |
|-------|--------|-------------|
| `--csv` | `data.csv` | Caminho para o arquivo export CSV |
| `--output-dir` | `.` | Diretório de saída para imagens |
| `--dry-run` | off | Apenas simular, não copiar arquivos |

## Estrutura de Pastas Esperada

```
VIDEOS/IND-F3-01-ROE/
├── ROTEIRO.md
├── NOTAS_EDICAO.md
├── CHECKLIST.md
└── data/
    ├── data.csv              # Export do NightCafe
    ├── process_images.py     # Este script
    ├── IMAGENS.md            # Tabela gerada
    └── *.png                 # Imagens renomeadas
```

## Prompt Base (NightCafe)

Copie este prompt no início de todo prompt no NightCafe:

```
minimalist flat cartoon illustration, thick uniform navy outlines (#1F2A37), flat solid fills, no gradients, no texture, single flat offset shadow, limited palette of five colors max (off-white #F5F3EE, navy #1F2A37, gold #D4AF37, blue #2563EB, warm grey #D8D5CE), simple geometric shapes with rounded corners, one clear focal object, generous empty space, centered composition, 4:5 portrait, no text.
```

## Mapeamento Padrão de Nomes

| ID (8 chars) | Nome do Arquivo | Uso no Roteiro |
|--------------|-----------------|----------------|
| `0sVLVh78` | `card-ficha-branco.png` | Título do vídeo |
| `7VTE35H` | `barra-tendencia.png` | Comparação ROI × renda fixa |
| `9Wajor4j` | `bancada-impressora-ana.png` | Exemplo Ana |
| `Eq5oGvh1` | `bloco-diferenca.png` | Bloco da armadilha |
| `HBxh97c3` | `mao-escolhendo-cartao.png` | Gancho inicial |
| `LtOQHLfG` | `moeda-dobrar.png` | Moeda caindo/turbinando |
| `aAemJhe` | `placas-iguais.png` | Placas ✔/✘ da ficha |
| `oDAvbn4` | `padrao-diamantes.png` | Padrão de fundo |
| `rmbY3v4` | `engrenagens.png` | Indicador/processo |
| `sfgdFk0` | `alavanca-pesar.png` | Alavancagem |
| `GkcVMIQ` | `moeda-trapando.png` | Dívida inflando ROE |
| `NIzUjHt` | `selo-livro.png` | Selo de qualidade |
| `OAqJxqM` | `impressora-3d.png` | Imagem principal |
| `cNXGeCI` | `painel-dados.png` | Painel de dados |
| `fmRm5Kn` | `caixa-cash.png` | Caixa de caixa |
| `rLnb9D9` | `icones-indicadores.png` | Ícones dos irmãos |

## Configurando Git para Versionamento

O `.gitignore` deve ter estas exceções:

```gitignore
*.mp4
*.ogg
*.log

# Imagens do NightCafe - versionar separadamente por pasta
!marketing/VIDEOS/*/data/*.png
!marketing/VIDEOS/*/data/*.jpg
!marketing/VIDEOS/*/IMAGENS.md

# Arquivos temporários do NightCafe (não versionar)
marketing/VIDEOS/*/data.csv
```

## Passos Posteriores

1. Adicionar imagens ao commit: `git add marketing/VIDEOS/IND-F3-01-ROE/data/*.png`
2. Atualizar `.gitignore` se nova pasta
3. Atualizar `ROTEIRO.md` com referências às imagens

## Reutilização em Outros Indicadores

Copie a pasta `data/` e ajuste:
1. Atualize `ID_TO_FILENAME` em `process_images.py` conforme os novos prompts
2. Gere novo `IMAGENS.md`
3. Commit as novas imagens

## Referências

- ROTEIRO.md: Estrutura de roteiro oficial
- LINHA_EDITORIAL.md: Diretrizes de conteúdo
- SERIE_INDICADORES.md: Padrões da série