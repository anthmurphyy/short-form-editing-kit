#!/usr/bin/env python3
"""Calcula las zonas seguras de un video vertical.

Uso:
    python3 safe_zone.py 1080 1920

Zonas (porcentajes del alto, pensados para Reels/TikTok/Shorts):
- Cara: centrada, tercio superior-medio. Nada encima del rostro.
- Texto: debajo de la mandibula, entre cuello y pecho.
- Animaciones: centradas frente al creador.
- Evitar: franja superior (titulo de la app) y franja inferior
  (descripcion, botones y barra de progreso).
"""

import argparse


def safe_zones(width, height):
    def zone(name, y_top_pct, y_bottom_pct, x_margin_pct=8):
        return {
            "name": name,
            "x_min": round(width * x_margin_pct / 100),
            "x_max": round(width * (100 - x_margin_pct) / 100),
            "y_min": round(height * y_top_pct / 100),
            "y_max": round(height * y_bottom_pct / 100),
        }

    return [
        zone("Cara (centrada, nada encima)", 12, 45),
        zone("Animaciones (centradas frente al creador)", 38, 62),
        zone("Texto / subtitulos (cuello a pecho)", 58, 72),
        zone("Evitar: interfaz superior", 0, 10, x_margin_pct=0),
        zone("Evitar: interfaz inferior y botones", 78, 100, x_margin_pct=0),
    ]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("width", type=int, help="Ancho del video en pixeles")
    parser.add_argument("height", type=int, help="Alto del video en pixeles")
    args = parser.parse_args(argv)

    print(f"Zonas seguras para {args.width}x{args.height}:\n")
    for z in safe_zones(args.width, args.height):
        print(f"- {z['name']}")
        print(f"  x: {z['x_min']}-{z['x_max']} px   y: {z['y_min']}-{z['y_max']} px")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
