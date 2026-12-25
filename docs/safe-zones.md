# Zonas seguras en video vertical

Las apps (Instagram, TikTok, YouTube Shorts) dibujan botones y textos encima de tu video. Si tu contenido importante cae debajo de esa interfaz, se pierde.

## Las tres zonas

### 🔴 Zona de la cara
- El rostro del creador va **centrado** en el encuadre.
- Nada se coloca encima de la cara: ni texto, ni logos, ni animaciones.

### 🔵 Zona de texto
- Los subtítulos van **debajo de la mandíbula, entre el cuello y el pecho**.
- Bloques de **2-3 palabras** máximo por línea.
- El tamaño se ajusta al encuadre: si el creador grabó cerca, el texto se adapta; nunca tan grande que se coma la zona ni tan pequeño que pierda presencia.

### 🟢 Zona de animaciones
- Gráficos, logos e imágenes van **centrados frente al creador**.
- Aunque los botones de la app recorten un lado, la animación se mantiene centrada: se ve como una sola pieza con el video.
- Usa **logos e imágenes reales**, no iniciales ni tarjetas blancas con letras.

## Excepción

Si el video de referencia es muy movido o el estilo pide otra composición, se replica la referencia. La zona segura es el punto de partida, no una cárcel.

## Calculadora

```bash
python3 scripts/safe_zone.py 1080 1920
```

Devuelve las coordenadas recomendadas de cada zona para tu resolución.
