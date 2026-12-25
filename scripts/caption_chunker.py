#!/usr/bin/env python3
"""Convierte un guion en bloques de subtitulos .srt de 2-3 palabras.

Uso:
    python3 caption_chunker.py guion.txt --words 3 --seconds 0.9 -o subtitulos.srt

Sin dependencias externas. La duracion por bloque es una estimacion:
ajusta los tiempos contra la voz real en tu editor.
"""

import argparse
import sys


def chunk_words(text, words_per_block):
    """Parte el texto en bloques de N palabras, respetando frases cortas."""
    blocks = []
    for line in text.splitlines():
        words = line.split()
        for i in range(0, len(words), words_per_block):
            blocks.append(" ".join(words[i:i + words_per_block]))
    return [b for b in blocks if b]


def format_timestamp(seconds):
    millis = int(round(seconds * 1000))
    hours, millis = divmod(millis, 3_600_000)
    minutes, millis = divmod(millis, 60_000)
    secs, millis = divmod(millis, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def to_srt(blocks, seconds_per_block):
    entries = []
    for i, block in enumerate(blocks):
        start = i * seconds_per_block
        end = start + seconds_per_block
        entries.append(
            f"{i + 1}\n{format_timestamp(start)} --> {format_timestamp(end)}\n{block}\n"
        )
    return "\n".join(entries)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", help="Archivo de texto con el guion")
    parser.add_argument("--words", type=int, default=3,
                        help="Palabras por bloque (2 o 3 recomendado)")
    parser.add_argument("--seconds", type=float, default=0.9,
                        help="Duracion estimada de cada bloque en segundos")
    parser.add_argument("-o", "--output", help="Archivo .srt de salida (defecto: stdout)")
    args = parser.parse_args(argv)

    if args.words < 1:
        parser.error("--words debe ser al menos 1")
    if args.seconds <= 0:
        parser.error("--seconds debe ser mayor que 0")

    with open(args.script, encoding="utf-8") as fh:
        text = fh.read()

    srt = to_srt(chunk_words(text, args.words), args.seconds)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(srt)
        print(f"Escrito {args.output}", file=sys.stderr)
    else:
        print(srt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
