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
  Audio: DECISIÓN CREATIVA — puede ser VOZ EN OFF o LABIOS

ESCENA 2 — PROBLEMA (8-17 seg)
  Objetivo: Empatía. El espectador se identifica con el pain point.
  Acción: Expresión de frustración / demostración visual del problema
  Audio: DECISIÓN CREATIVA — puede ser VOZ EN OFF o LABIOS

ESCENA 3 — SOLUCIÓN + BENEFICIO (17-26 seg)
  Objetivo: Presentar el producto y mostrar el resultado en una sola escena.
  Acción: Uso real del producto → resultado tangible visible
  Audio: DECISIÓN CREATIVA — puede ser VOZ EN OFF o LABIOS

ESCENA 4 — CTA (26-35 seg)
  Objetivo: Mover a la acción. Cierre con urgencia o confianza.
  Acción: Mirada directa a cámara + producto en mano + gesto de señalar/recomendar
  Audio: DECISIÓN CREATIVA — puede ser VOZ EN OFF o LABIOS
```

---

## PASO 3 — Guión y Decisión de Tipo de Audio

Para cada escena decide el tipo de audio y escribe el texto correspondiente.

### Tipos de audio posibles

| Tipo | Descripción |
|------|-------------|
| **VOZ EN OFF** | La persona actúa/reacciona. La voz se graba por separado y se añade en montaje. Los labios no se mueven en el vídeo. |
| **LABIOS** | La persona habla directamente a cámara. Kling anima los labios moviéndose. La voz se añade en montaje sincronizada. |

### Criterio de decisión por escena

Para cada escena evalúa qué opción genera mayor impacto narrativo:

**Usa LABIOS cuando:**
- La persona mira directamente a cámara en esa escena
- El guión es una frase corta y directa que gana fuerza dicha en primera persona visible
- Quieres crear conexión emocional inmediata (la cara que habla engancha más)
- El hook es una frase de impacto dicha mirando al espectador ("esto me cambió la vida")
- La solución o el CTA gana credibilidad con la persona explicándolo en cámara

**Usa VOZ EN OFF cuando:**
- La persona está haciendo algo con las manos (aplicar, usar, mostrar)
- La acción visual es lo más importante y los labios moviéndose distraerían
- El encuadre no incluye la cara completa (close-up de manos, producto, detalle)
- La emoción se transmite mejor con expresión facial sin habla (shock, sorpresa, alivio)
- Quieres combinar narración con acción simultánea

**No hay regla fija por escena** — decide lo que funcione mejor narrativamente para ese vídeo concreto.

### Reglas del guión

- **Ritmo de habla UGC**: ~2.5 palabras/segundo (natural, no rápido)
- **Palabras por clip de 7-9 seg**: máximo 20 palabras en LABIOS, hasta 25 en VOZ EN OFF
- **Tono**: coloquial, primera persona, como si hablara con un amigo. Nunca sonar a anuncio corporativo
- **Idioma del guión**: el que hable el mercado objetivo (el usuario lo especifica o se infiere)
- El guión completo debe fluir como un monólogo continuo aunque se divida en escenas

### Estructura del texto por escena

```
TIPO: [VOZ EN OFF / LABIOS]
TEXTO: "[frase exacta que se dice en esa escena]"
PALABRAS: [número] | DURACIÓN ESTIMADA: [X seg]
NOTA: [instrucción de montaje si aplica — "añadir en post sobre el clip", "sincronizar con labios", etc.]
```

---

## PASO 4 — Generación de Prompts de Imagen (Nano Banana)

Para cada escena, genera **UN único prompt de imagen START**.
Kling 3.0 animará desde ese frame — no se necesita frame END.

**Si la escena es LABIOS**: la persona debe tener la boca ligeramente abierta o en posición natural de habla.
**Si la escena es VOZ EN OFF**: la expresión facial refleja la emoción de la escena, sin posición de habla.

**Estructura obligatoria de cada prompt Nano Banana:**

```
[DESCRIPCIÓN DE PERSONA detallada de la referencia], [ACCIÓN ESPECÍFICA en ese frame],
[SI LABIOS: mouth slightly open, natural speaking expression],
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

## PASO 5 — Generación de Prompts de Vídeo (Kling 3.0)

Para cada escena, genera **UN prompt de vídeo** que describe el movimiento que Kling genera partiendo del frame START.

**Estructura obligatoria de cada prompt Kling 3.0:**

```
[PERSONA de la referencia] [ESTADO INICIAL del frame START],
[MOVIMIENTO ESPECÍFICO que ocurre durante el clip],
[SI LABIOS: mouth moving naturally as if speaking, lips articulating words, realistic speech animation],
[PRODUCTO: descripción visual + movimiento si aplica],
[DINÁMICA DE CÁMARA: deducida de la imagen de referencia],
[LUZ Y AMBIENTE],
UGC style, authentic, no color grading, vertical 9:16, no audio, no music, no text overlay
```

**Reglas de prompt vídeo Kling:**
- Empezar describiendo el estado del frame START
- Si es LABIOS: incluir `mouth moving naturally as if speaking, lips articulating words`
- Si es VOZ EN OFF: NO incluir ninguna referencia a movimiento de labios
- El movimiento de cámara se deduce de la imagen de referencia — no impongas handheld por defecto
- Incluir siempre "no audio, no music, no text overlay" al final
- Óptimo: 80-100 palabras por prompt

---

## PASO 6 — Output Final

Entregar en el formato definido en `agent/output_template.md`.

El output incluye:
1. Resumen del concepto creativo
2. Las 4 escenas con guión + image prompt START + video prompt
3. Guión completo listo para grabar (todo junto)
4. Tabla de producción con el orden exacto
5. Instrucciones paso a paso de generación y montaje
