# -*- coding: utf-8 -*-
"""Exporta as legendas embutidas num projeto Shotcut (.mlt) para .srt.

O Shotcut guarda as legendas numa propriedade `text` de um filtro
`subtitle_feed` (SRT embutida). Este script a extrai e grava como .srt
separado — é o arquivo que vai ao upload no YouTube (a faixa `mov_text`
do export não é importada pelo Studio como legenda editável).

Uso:
    py tools/export_mlt_srt.py <projeto.mlt> <saida.srt>

Exemplo (IND-F3-01-ROE, projeto canônico em tratamento/):
    py tools/export_mlt_srt.py "marketing/VIDEOS/IND-F3-01-ROE/tratamento/IND-F3-01-ROE.mlt" "marketing/VIDEOS/IND-F3-01-ROE/tratamento/legendas.srt"

Regras:
- Sempre reexportar o .srt DEPOIS de qualquer edição das legendas no
  Shotcut — o .mlt é a fonte, o .srt é derivado.
- O .srt gerado deve corresponder exato às legendas queimadas no
  export; conferir o número de cues e o fim (cue última deve bater com
  o fim da fala, ~1:42 no ROE).
- O .mlt é a fonte: se o texto das legendas mudar, é no painel de
  Legendas do Shotcut, nunca editar o .srt à mão.
"""
import re
import sys
import xml.etree.ElementTree as ET


def extrair_texto_legendas(mlt_path):
    """Lê o .mlt e devolve o texto SRT embutido no filtro subtitle_feed."""
    tree = ET.parse(mlt_path)
    root = tree.getroot()
    textos = []
    for filt in root.iter("filter"):
        mlt_service = None
        text = None
        for p in filt:
            if p.tag == "property":
                key = p.get("name")
                if key == "mlt_service":
                    mlt_service = (p.text or "").strip()
                elif key == "text":
                    text = p.text or ""
        if mlt_service == "subtitle_feed" and text:
            textos.append(text)
    if not textos:
        raise SystemExit("nenhum filtro subtitle_feed com texto encontrado no .mlt")
    if len(textos) > 1:
        print("aviso: %d filtros subtitle_feed; usando o primeiro" % len(textos), file=sys.stderr)
    return textos[0]


def parsear_srt(raw):
    """Texto SRT -> lista de (idx, timestamp, texto)."""
    linhas = raw.replace("\r\n", "\n").split("\n")
    cues = []
    i = 0
    while i < len(linhas):
        if re.match(r"^\d+$", linhas[i].strip()):
            idx = linhas[i].strip()
            ts = linhas[i + 1].strip()
            partes = []
            j = i + 2
            while j < len(linhas) and not re.match(r"^\d+$", linhas[j].strip()) and "-->" not in linhas[j]:
                if linhas[j].strip():
                    partes.append(linhas[j].strip())
                j += 1
            cues.append((idx, ts, " ".join(partes)))
            i = j
        else:
            i += 1
    return cues


def escrever_srt(cues, out_path):
    with open(out_path, "w", encoding="utf-8", newline="\r\n") as f:
        for idx, ts, txt in cues:
            f.write("%s\n%s\n%s\n\n" % (idx, ts, txt))


def main():
    if len(sys.argv) != 3:
        print(__doc__, file=sys.stderr)
        sys.exit(1)
    mlt_path, out_path = sys.argv[1], sys.argv[2]
    raw = extrair_texto_legendas(mlt_path)
    cues = parsear_srt(raw)
    escrever_srt(cues, out_path)
    if cues:
        print("%d cues; primeira %s; última %s" % (len(cues), cues[0][1], cues[-1][1]))
        for idx, ts, txt in cues:
            if not txt:
                print("atencao: cue %s sem texto em %s" % (idx, ts), file=sys.stderr)


if __name__ == "__main__":
    main()
