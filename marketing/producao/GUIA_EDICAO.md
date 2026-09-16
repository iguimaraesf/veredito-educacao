# Guia de Edição — Padrão do Canal

Workflow único para todos os vídeos: **OBS** (gravação) → **Audacity** (áudio) →
**CapCut** (montagem). As notas específicas de cada vídeo ficam em
`../VIDEOS/NN-NOME/NOTAS_EDICAO.md` — este arquivo é o que não muda.

---

## 1. Por que gravar em blocos

Todo roteiro do projeto é dividido em blocos de função única. Grava-se bloco a bloco,
não o vídeo inteiro de uma vez.

- Memorizar 15–70 s é viável; 5 min não é.
- Errou o bloco 3, regrava só o bloco 3.
- Cada bloco sai com foco total — áudio mais limpo, menos hesitação.
- Permite corte seco entre blocos, que é o que dá aparência profissional.

O vídeo parece fluido, mas foi construído aos pedaços. É assim que se faz.

---

## 2. OBS — gravação

```
Cena "Câmera":  webcam + headset
Cena "App":     captura de tela do Veredito + câmera em picture-in-picture

Áudio:   entrada = headset, volume ≈ -6 dB (não encostar no máximo)
Vídeo:   1920×1080, 60 fps  (1280×720 se a máquina reclamar)
Bitrate: 6000–8000 kbps
Saída:   VIDEOS/NN-NOME/GRAVACOES_BRUTAS/
```

Rotina por bloco: Start Recording → 1 s de silêncio → fala → 1 s de silêncio → Stop.
O silêncio nas pontas dá margem de corte na edição.

Se errar: para, respira 5 s, recomeça o bloco do início. Nunca conserta no meio.

---

## 3. Audacity — áudio (~10 min por bloco)

1. Abrir o arquivo do bloco
2. `Select > All` → `Effect > Noise Reduction` (padrão resolve)
3. `Effect > Normalize` (padrão)
4. Cortar silêncios > 2 s — `View > Spectrogram` deixa visível
5. `Export > MP3`, 192 kbps → `AUDIO_LIMPO/BN_NOME.mp3`

Deixar alguma respiração entre frases. Áudio sem respiro soa artificial.

---

## 4. CapCut — montagem (~45 min)

1. Importar os blocos na ordem
2. **Cortes secos** entre blocos — sem fade, sem transição
3. Áudio limpo do Audacity substituindo o original
4. Música de fundo instrumental em **-30 dB** (quase inaudível, só preenche silêncio)
5. Lettering conforme a coluna **Vídeo** do roteiro
6. Nenhum efeito além disso
7. Export MP4 1080p, qualidade alta

### Lettering — padrão do canal

| Item | Regra |
|---|---|
| Fonte | Arial Bold |
| Entrada | por baixo, subindo |
| Largura | no máximo metade da tela |
| Cor padrão | branco |
| Ênfase positiva | azul `#2563eb` |
| Ênfase de destaque | dourado `#D4AF37` |
| Negação / termo proibido | branco com risco vermelho por cima |
| Duração | entra quando a fala começa, sai quando termina |

Lettering existe para reforçar a palavra dita, não para escrever a frase inteira.

---

## 5. Corte seco para a tela do app

**Opção A — ao vivo (mais fácil, mais natural).** Grava no OBS alternando de cena:
fala na câmera → Alt+Tab → cena "App" → volta. Na edição é só cortar.

**Opção B — separado (mais controle).** Grava a câmera, depois grava só a tela com
voz over. Na edição: câmera fala → corte seco → tela → corte seco → câmera.

Para demonstração de app, a Opção B costuma render melhor: dá para refazer o clique
sem refazer a fala.

**Regra de clique:** clicar devagar e pausar meio segundo depois de cada clique. O
espectador precisa de tempo para achar o que mudou na tela.

---

## 6. Estrutura de pastas por vídeo

```
VIDEOS/NN-NOME/
├── ROTEIRO.md
├── CHECKLIST.md
├── NOTAS_EDICAO.md
├── GRAVACOES_BRUTAS/     B1_NOME_take1.mp4 …
├── AUDIO_LIMPO/          B1_NOME.mp3 …
├── EDICAO/               projeto do CapCut + FINAL.mp4
└── PUBLICACAO/           thumbnail.png · descricao.txt · tags.txt · PUBLICADO_EM.txt
```

---

## 7. Verificação antes do export

- [ ] Duração dentro do alvo do roteiro
- [ ] Áudio audível do início ao fim, sem ruído de fundo
- [ ] Cortes secos, sem transição sobrando
- [ ] Sem pausa > 3 s
- [ ] Lettering sincronizado e dentro do padrão
- [ ] Música quase imperceptível
- [ ] Nenhum dado pessoal visível na captura de tela (saldo real, e-mail, CPF)

O último item é o que mais escapa em vídeo de demonstração de app.
