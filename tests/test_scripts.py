import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

from caption_chunker import chunk_words, format_timestamp, to_srt
from safe_zone import safe_zones


def test_chunk_words_three():
    assert chunk_words("uno dos tres cuatro cinco", 3) == ["uno dos tres", "cuatro cinco"]


def test_chunk_words_respects_lines():
    assert chunk_words("hola mundo\nesto es una prueba", 2) == [
        "hola mundo", "esto es", "una prueba",
    ]


def test_format_timestamp():
    assert format_timestamp(0) == "00:00:00,000"
    assert format_timestamp(61.5) == "00:01:01,500"


def test_to_srt():
    srt = to_srt(["hola mundo"], 0.9)
    assert "00:00:00,000 --> 00:00:00,900" in srt
    assert "hola mundo" in srt


def test_safe_zones_vertical():
    zones = {z["name"]: z for z in safe_zones(1080, 1920)}
    texto = zones["Texto / subtitulos (cuello a pecho)"]
    assert texto["y_min"] == round(1920 * 0.58)
    assert texto["x_min"] < texto["x_max"]


if __name__ == "__main__":
    test_chunk_words_three()
    test_chunk_words_respects_lines()
    test_format_timestamp()
    test_to_srt()
    test_safe_zones_vertical()
    print("OK: todas las pruebas pasan")
