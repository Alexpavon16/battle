# Flujo de Trabajo — UGC Creator

## PASO 0 — Recepción de Input

Al recibir la petición del usuario, extrae y confirma:

| Campo | Descripción |
|-------|-------------|
| **Producto** | Nombre, categoría, beneficio clave |
| **Persona/Perfil** | Género, edad aproximada, estilo, tono |
| **Objetivo del anuncio** | Awareness / Conversión / Retención |
| **Emoción dominante** | Curiosidad / Urgencia / Confianza / Alegría |
| **Referencia visual** | Imagen aportada por el usuario |

Si falta algún dato crítico (producto o persona), pídelo antes de continuar.

---

## PASO 1 — Análisis de Imagen de Referencia

Analiza la imagen aportada e identifica:

- **Producto**: color, textura, packaging, tamaño relativo, características visuales
- **Persona**: fisionomía, tono de piel, color y largo de cabello, ropa, edad estimada
- **Entorno**: fondo, iluminación, paleta de colores predominante
- **Mood**: energía de la imagen (calma, dinámico, íntimo, aspiracional)

Estos datos se incorporan literalmente en todos los prompts generados.

---

## PASO 2 — Estructura Narrativa UGC (siempre 4 escenas)

Las 4 escenas son fijas e inamovibles:

```
ESCENA 1 — HOOK (0-8 seg)
  Objetivo: Detener el scroll. Sorpresa o identificación inmediata.
  Acción: Reacción impactante / situación relatable / resultado visible de golpe

ESCENA 2 — PROBLEMA (8-17 seg)
  Objetivo: Empatía. El espectador se identifica con el pain point.
  Acción: Expresión de frustración / demostración visual del problema

ESCENA 3 — SOLUCIÓN + BENEFICIO (17-26 seg)
  Objetivo: Presentar el producto y mostrar el resultado en una sola escena.
  Acción: Uso real del producto → resultado tangible visible

ESCENA 4 — CTA (26-35 seg)
  Objetivo: Mover a la acción. Cierre con urgencia o confianza.
  Acción: Mirada directa a cámara + producto en mano + gesto de señalar/recomendar
```

---

## PASO 3 — Generación de Prompts de Imagen (Nano Banana)

Para cada escena, genera **UN único prompt de imagen START**.
Kling 3.0 animará desde ese frame — no se necesita frame END.

**Estructura obligatoria de cada prompt Nano Banana:**

```
[DESCRIPCIÓN DE PERSONA detallada de la referencia], [ACCIÓN ESPECÍFICA en ese frame],
[PRODUCTO con descripción visual exacta si aparece], [ENTORNO y setting],
[ILUMINACIÓN: extraída de la imagen de referencia o inferida del contexto],
[ENCUADRE: close-up/medium shot/OTS — según lo que mejor sirva a la escena],
[ESTILO DE CÁMARA: deducido de la imagen de referencia — puede ser handheld, tripod, drone, steady, selfie],
photorealistic, UGC aesthetic, candid, authentic,
8K, sharp focus, natural skin texture, no filters, aspect ratio 9:16
```

**Reglas de prompt imagen:**
- Nunca usar palabras genéricas: "beautiful", "amazing", "stunning"
- Siempre especificar la posición exacta del producto si aparece en el frame
- Siempre incluir micro-expresión facial de la persona
- El estilo visual debe ser coherente en los 4 prompts de imagen
- La descripción de la persona debe ser idéntica palabra por palabra en los 4 prompts

---

## PASO 4 — Generación de Prompts de Vídeo (Kling 3.0)

Para cada escena, genera **UN prompt de vídeo** que describe el movimiento que Kling genera partiendo del frame START.

**Estructura obligatoria de cada prompt Kling 3.0:**

```
[PERSONA de la referencia] [ESTADO INICIAL del frame START],
[MOVIMIENTO ESPECÍFICO que ocurre durante el clip],
[PRODUCTO: descripción visual + movimiento si aplica],
[DINÁMICA DE CÁMARA: deducida de la imagen de referencia — steady tripod / slow push in / static / aerial / selfie-style / etc.],
[LUZ Y AMBIENTE],
UGC style, authentic, no color grading, vertical 9:16, no audio, no music, no text overlay
```

**Reglas de prompt vídeo Kling:**
- Empezar describiendo el estado del frame START (para que Kling sepa de dónde parte)
- Describir el movimiento/acción que ocurre durante el clip
- **El movimiento de cámara se deduce de la imagen de referencia** — si la referencia es un selfie, cámara frontal; si es exterior con encuadre limpio, cámara estática; si es íntimo/casual, ligero handheld. No impongas handheld por defecto
- Incluir siempre "no audio, no music, no text overlay" al final
- Óptimo: 80-100 palabras por prompt

---

## PASO 5 — Output Final

Entregar en el formato definido en `agent/output_template.md`.

El output incluye:
1. Resumen del concepto creativo
2. Las 4 escenas con 1 image prompt START + 1 video prompt cada una
3. Tabla de producción con el orden exacto
4. Instrucciones paso a paso de generación
