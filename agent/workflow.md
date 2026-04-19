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

## PASO 2 — Estructura Narrativa UGC

Define 5 escenas estándar para el vídeo (adaptables a 4 o 6):

```
ESCENA 1 — HOOK (0-6 seg)
  Objetivo: Detener el scroll. Sorpresa o identificación inmediata.
  Acción: La persona reacciona al producto / situación problema / antes-después

ESCENA 2 — PROBLEMA (6-14 seg)
  Objetivo: Empatía. El espectador se identifica con el pain point.
  Acción: Expresión facial de frustración / demostración del problema

ESCENA 3 — SOLUCIÓN (14-22 seg)
  Objetivo: Presentar el producto como respuesta obvia.
  Acción: Unboxing / primer uso / "descubrimiento"

ESCENA 4 — BENEFICIO EN ACCIÓN (22-30 seg)
  Objetivo: Mostrar el resultado tangible.
  Acción: Uso real del producto, resultado visible en persona

ESCENA 5 — REACCIÓN / PRUEBA SOCIAL (30-38 seg)
  Objetivo: Generar confianza. Humanizar.
  Acción: Reacción genuina, sonrisa, gesto de aprobación, hablar a cámara

ESCENA 6 — CTA (38-44 seg)
  Objetivo: Mover a la acción.
  Acción: Señalar / mostrar producto + gesto directo a cámara
```

---

## PASO 3 — Generación de Prompts de Imagen (Nano Banana)

Para cada escena, genera **DOS prompts de imagen**:

### Prompt START (frame inicial de la escena)
### Prompt END (frame final de la escena)

**Estructura obligatoria de cada prompt Nano Banana:**

```
[DESCRIPCIÓN DE PERSONA detallada de la referencia], [ACCIÓN ESPECÍFICA en ese frame],
[PRODUCTO con descripción visual exacta], [ENTORNO y setting],
[ILUMINACIÓN: natural/difusa/golden hour/etc.], [ENCUADRE: close-up/medium shot/OTS],
[ESTILO: photorealistic, UGC aesthetic, handheld camera feel, candid],
[CALIDAD: 8K, sharp focus, natural skin texture, no filters],
aspect ratio 9:16
```

**Reglas de prompt imagen:**
- Nunca usar palabras genéricas: "beautiful", "amazing", "stunning"
- Siempre especificar la posición exacta del producto en el frame
- Siempre incluir micro-expresión facial de la persona
- El estilo visual debe ser coherente en los 12 prompts (START+END x 6 escenas)

---

## PASO 4 — Generación de Prompts de Vídeo (Kling 3.0)

Para cada escena, genera **UN prompt de vídeo** que describe el movimiento entre START y END.

**Estructura obligatoria de cada prompt Kling 3.0:**

```
[PERSONA de la referencia] [MOVIMIENTO ESPECÍFICO de la acción],
[PRODUCTO: descripción visual + movimiento del producto si aplica],
[DINÁMICA DE CÁMARA: handheld slight shake / slow push in / rack focus / etc.],
[DURACIÓN IMPLÍCITA: slow / normal pace / quick],
[LUZ Y AMBIENTE],
[ESTILO: UGC, authentic, no color grading, vertical 9:16],
no audio, no music, no text overlay
```

**Reglas de prompt vídeo Kling:**
- Empezar siempre con el sujeto principal (persona o producto)
- El movimiento debe conectar lógicamente el frame START con el END
- Especificar si la cámara se mueve o es estática
- Incluir siempre "no audio, no music" al final
- Máximo 150 palabras por prompt

---

## PASO 5 — Output Final

Entregar en el formato definido en `agent/output_template.md`.

El output incluye:
1. Resumen del concepto creativo
2. Las 6 escenas con START image prompt + END image prompt + Video prompt
3. Tabla de correspondencia imagen→vídeo
4. Instrucciones de producción (orden de generación)
