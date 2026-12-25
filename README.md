# Short-Form Editing Kit

Kit open source para editores de video vertical: zonas seguras, subtítulos legibles, checklist de hook y control de calidad antes de publicar.

Open-source kit for short-form video editors: safe zones, readable captions, a hook checklist, and pre-publish quality control.

Creado por [Anthony (@anthmurphyy)](https://github.com/anthmurphyy), editor y director creativo de contenido corto.

## Qué incluye / What's inside

| Recurso | Para qué sirve |
|---|---|
| [`docs/safe-zones.md`](docs/safe-zones.md) | Dónde poner cara, texto y animaciones sin que la interfaz tape tu video |
| [`docs/captions.md`](docs/captions.md) | Reglas de subtítulos: bloques de 2-3 palabras, tamaño y sincronía |
| [`docs/hook-checklist.md`](docs/hook-checklist.md) | Revisión de los primeros 3 segundos |
| [`templates/qc-checklist.md`](templates/qc-checklist.md) | Checklist final antes de entregar o publicar |
| [`templates/editing-brief.md`](templates/editing-brief.md) | Plantilla de brief por cliente o proyecto |
| [`scripts/caption_chunker.py`](scripts/caption_chunker.py) | Convierte un guion en bloques de subtítulos `.srt` de 2-3 palabras |
| [`scripts/safe_zone.py`](scripts/safe_zone.py) | Calcula las coordenadas de la zona segura para tu resolución |

## Uso rápido / Quick start

Generar subtítulos en bloques de 3 palabras desde un guion:

```bash
python3 scripts/caption_chunker.py guion.txt --words 3 --seconds 0.9 -o subtitulos.srt
```

Calcular la zona segura de un video vertical 1080×1920:

```bash
python3 scripts/safe_zone.py 1080 1920
```

Sin dependencias: solo necesitas Python 3.

## Principios / Principles

1. **La cara manda.** Nada tapa el rostro del creador.
2. **Texto corto y grande.** Bloques de 2-3 palabras, legibles en un teléfono.
3. **El hook se gana en 3 segundos.** Si el inicio no promete algo claro, se reescribe.
4. **Verificar antes de entregar.** Subtítulos sincronizados hasta el final, logos reales, números en dígito.

## Contribuir / Contributing

¿Editas contenido corto y tienes una regla que te funciona? Abre un issue o un pull request. Revisa [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Licencia / License

[MIT](LICENSE). Úsalo, modifícalo y compártelo.
