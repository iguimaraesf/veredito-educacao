"""Mede as palavras faladas de um roteiro da Serie dos Indicadores.

Uso:
    py tools/count_indicator_words.py marketing/VIDEOS/IND-F3-01-ROE/ROTEIRO.md

Dois formatos sao aceitos:
  1. Roteiro canonico (2 colunas): cada fala e a primeira celula da linha,
     comecando por `| "`, dentro de um bloco `## B<n>`. So contam os blocos B1..B9:
     Timing, Metadados e tabelas de comparacao ficam fora.
  2. Rascunho (`docs/temp/`): fala na linha `**Fala:** "..."`, dentro de `### <nome> -- m:ss`.

A duracao derivada usa ~120 palavras/minuto, a taxa real da locucao medida no
ROE v1 (749 palavras em 6:15). 150 ppm e regua de escrita, nao de locucao.

Bandas: 520-640 palavras no formato de 5 min; 140-180 no formato curto (~2 min), em
que a fala ocupa ~80 s dos 120 s e o resto e cartela e silencio.

Regras: docs/PRATICAS.md e marketing/estrategia/SERIE_INDICADORES.md S6.
"""

import io
import re
import sys

PPM_LOCUCAO = 120
TETO_PPM_POR_BLOCO = 130
BANDA_MIN, BANDA_MAX = 520, 640   # formato 5 min (SERIE_INDICADORES.md S6)
# Formato curto (feed vertical, ~2 min): a fala ocupa s60-70 s dos 120 s; o resto e
# cartela e silencio. Usar quando o roteiro e declarado como 2 min.
BANDA_CURTA_MIN, BANDA_CURTA_MAX = 140, 180


def blocks_canonicos(text):
    # Um bloco termina no proximo heading "## " (Timing, Metadados, verificacao e
    # tabelas de comparacao nao podem entrar na contagem de fala).
    out = []
    for sec in re.split(r"^## ", text, flags=re.M)[1:]:
        nome = sec.splitlines()[0].strip()
        if not re.match(r"B\d+\b", nome):
            continue
        corpo = sec
        words = 0
        for linha in corpo.splitlines():
            linha = linha.strip()
            if linha.startswith('| "'):
                celula = linha.split("|")[1].strip().strip('"')
                words += len(celula.split())
        out.append((nome.split()[0], words))
    return out


def blocks_rascunho(text):
    out = []
    for sec in re.split(r"^## ", text, flags=re.M):
        blocos = re.split(r"^### ", sec, flags=re.M)[1:]
        for b in blocos:
            nome = b.splitlines()[0].strip()
            falas = re.findall(r'\*\*Fala:\*\* "(.*?)"', b, flags=re.S)
            words = sum(len(f.split()) for f in falas)
            m = re.search(r"---\s*(\d+):(\d+)", nome) or re.search(r"--\s*(\d+):(\d+)", nome)
            secs = int(m.group(1)) * 60 + int(m.group(2)) if m else 0
            out.append((nome, words, secs))
    return out


def main(path):
    text = io.open(path, encoding="utf-8").read()
    canonicos = blocks_canonicos(text)
    total = sum(w for _, w in canonicos)
    if canonicos and total:
        print("formato: roteiro canônico (2 colunas)")
        for nome, words in canonicos:
            derivado = round(words / PPM_LOCUCAO * 60 / 5) * 5
            ppm = round(words / derivado * 60) if derivado else 0
            flag = " << acima do teto" if ppm > TETO_PPM_POR_BLOCO else ""
            print(f"  {nome:<4} palavras={words:<4} derivado={derivado:>3}s ppm={ppm}{flag}")
        print(f"TOTAL palavras={total}  nominal={round(total / PPM_LOCUCAO * 60)}s")
    else:
        rasc = blocks_rascunho(text)
        total = sum(w for _, w, _ in rasc)
        print("formato: rascunho (**Fala:** em prosa)")
        for nome, words, secs in rasc:
            ppm = round(words / secs * 60) if secs else 0
            flag = " << acima do teto" if ppm > TETO_PPM_POR_BLOCO else ""
            print(f"  {nome:<55} palavras={words:<4} dur={secs:>3}s ppm={ppm}{flag}")
        print(f"TOTAL palavras={total}")

    if total <= 250:
        lo, hi, nome = BANDA_CURTA_MIN, BANDA_CURTA_MAX, "formato curto (2 min)"
    else:
        lo, hi, nome = BANDA_MIN, BANDA_MAX, "formato 5 min"
    faixa = "OK" if lo <= total <= hi else "FORA DA BANDA"
    print(f"banda {nome}: {lo}-{hi} palavras -> {faixa}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1])
