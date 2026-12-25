# Subtítulos que se leen

## Reglas base

- **2-3 palabras por bloque.** Nunca 4 o 5 en la misma línea.
- **Sincronizados hasta el final.** El último subtítulo importa tanto como el primero.
- **Números en dígito:** escribe «número 5», no «número cinco».
- **Palabra de énfasis:** resalta la palabra clave del bloque (color o peso), una por bloque.
- **Posición constante:** debajo de la mandíbula, entre cuello y pecho (ver [safe-zones.md](safe-zones.md)).
- Si la referencia no tiene subtítulos, el video va sin subtítulos. No agregues por costumbre.

## Generar bloques desde el guion

```bash
python3 scripts/caption_chunker.py guion.txt --words 3 --seconds 0.9 -o subtitulos.srt
```

- `--words`: palabras por bloque (2 o 3 recomendado).
- `--seconds`: duración estimada de cada bloque; ajusta después en tu editor contra la voz real.
- El `.srt` resultante se importa en DaVinci Resolve, Premiere o CapCut como punto de partida.

## Errores comunes

| Error | Corrección |
|---|---|
| Texto sobre la cara | Bajarlo a la zona azul |
| Bloques largos tipo párrafo | Partir en 2-3 palabras |
| Subtítulos que se desincronizan al final | Revisar el último tercio contra la voz |
| Iniciales en vez de logos | Buscar el logo real de la marca |
