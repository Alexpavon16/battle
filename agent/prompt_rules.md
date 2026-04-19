# Reglas de Prompting — Referencia Rápida

## Nano Banana — Reglas de Imagen

### Estructura base
```
[PERSONA], [ACCIÓN EN FRAME], [EXPRESIÓN FACIAL / SI LABIOS: mouth slightly open natural speaking expression],
[PRODUCTO si aplica], [ENTORNO], [LUZ], [ENCUADRE], [ESTILO DE CÁMARA],
photorealistic, UGC aesthetic, candid, authentic,
8K, natural skin texture, no filters, aspect ratio 9:16
```

### Encuadres UGC más efectivos
| Nombre | Cuándo usarlo |
|--------|---------------|
| `extreme close-up face` | Reacciones emocionales, hook, LABIOS |
| `medium shot waist up` | Presentación del producto, solución |
| `close-up hands holding product` | Demostración, textura, detalles |
| `over-the-shoulder POV` | Intimidad, autenticidad |
| `low angle looking up` | Empoderamiento, CTA |
| `selfie-style front camera` | LABIOS directo a cámara, testimonial |

### Iluminación UGC auténtica
- `soft natural window light` — interior de día
- `golden hour outdoor light` — exterior tarde
- `overcast diffused light` — exterior nublado (muy natural)
- `bathroom vanity light` — beauty/skincare
- `kitchen overhead warm light` — food/home
- `ring light glow` — si el personaje usa iluminación propia

### Palabras prohibidas en prompts de imagen
❌ beautiful, stunning, amazing, gorgeous, perfect, vibrant, epic, dramatic

### Palabras que dan autenticidad UGC
✅ candid, unposed, natural, authentic, raw, genuine, spontaneous, everyday

---

## Kling 3.0 — Reglas de Vídeo

> Kling anima desde 1 sola imagen START. El prompt debe describir el estado inicial + el movimiento que ocurre.

### Regla de labios (lip sync)

Cuando la escena es **LABIOS**, añadir obligatoriamente en el prompt de Kling:
```
mouth moving naturally as if speaking, lips articulating words, realistic speech animation, natural jaw movement
```

Cuando la escena es **VOZ EN OFF**, NO mencionar labios ni habla en el prompt de Kling. La persona actúa/reacciona sin hablar.

### Estilo de cámara — se deduce de la imagen de referencia

**NO uses handheld por defecto.** Analiza la imagen de referencia y elige:

| Si la referencia muestra... | Estilo de cámara a usar |
|-----------------------------|-------------------------|
| Selfie / cámara frontal | `selfie-style front camera, slight tilt` |
| Encuadre limpio exterior / luz natural | `static camera, steady frame` |
| Ambiente íntimo casual en interior | `subtle handheld, slight natural movement` |
| Plano de producto sobre superficie | `static overhead shot` o `static table-level shot` |
| Persona en movimiento / outdoor dinámico | `smooth tracking follow shot` |
| Plano cenital / flat lay | `static top-down camera` |

### Movimientos durante el clip
| Movimiento | Efecto | Cuándo |
|------------|--------|--------|
| `slow push in toward face` | Tensión, emoción | Problema, reacción |
| `rack focus from background to product` | Revelar producto | Solución |
| `subject moves naturally in frame` | Limpieza, claridad | Demostración |
| `slow pan following hand movement` | Seguir acción | Beneficio |
| `slight tilt up` | Expectativa, CTA | CTA final |

### Estructura prompt Kling (orden estricto)
1. Sujeto principal + estado del frame START
2. Movimiento/acción que ocurre en el clip
3. Si LABIOS: `mouth moving naturally as if speaking, lips articulating words, realistic speech animation`
4. Movimiento de cámara (deducido de referencia)
5. Luz y ambiente
6. Tags finales: `UGC style, authentic, vertical 9:16, no audio, no music, no text overlay`

### Longitud ideal
- Mínimo: 60 palabras
- Máximo: 120 palabras
- Óptimo: 80-100 palabras

---

## Guión — Reglas de Escritura

### Límites de palabras por escena (clip de 7-9 seg)
| Tipo de audio | Palabras máximas | Ritmo |
|---------------|-----------------|-------|
| LABIOS | 20 palabras | 2.5 palabras/seg — natural, no apresurado |
| VOZ EN OFF | 25 palabras | Puede ir ligeramente más rápido que los labios |

### Tono del guión UGC
- Primera persona siempre: "yo", "me", "mi"
- Frases cortas, coloquiales, como si hablara con un amigo
- Sin jerga corporativa: nunca "calidad premium", "solución innovadora", "producto revolucionario"
- Con imperfecciones naturales: pausas, énfasis, expresiones cotidianas
- El hook (E1) puede ser una exclamación, pregunta o frase de impacto sin contexto

### Arquetipos de guión por escena

Cualquier escena puede ser LABIOS o VOZ EN OFF. Elige el tipo que más impacto narrativo genere.

**ESCENA 1 — HOOK**
- LABIOS: "Espera, esto no puede ser real..." / "¿Por qué nadie me contó esto antes?" / "Esto me cambió todo."
- VOZ EN OFF: "Llevas años usando lo incorrecto para [problema]" / "Lo que estás a punto de ver..."

**ESCENA 2 — PROBLEMA**
- LABIOS: "Llevaba meses con [problema] y probé absolutamente todo." / "Nada me funcionaba, nada."
- VOZ EN OFF: narración mientras se muestra el problema visualmente — más impacto si el encuadre es close-up de manos o piel

**ESCENA 3 — SOLUCIÓN + BENEFICIO**
- LABIOS: "Empecé a usar esto y mira lo que pasó." / "Solo necesitas esto, te lo juro."
- VOZ EN OFF: narración mientras aplica o usa el producto — recomendado si la acción visual es el foco

**ESCENA 4 — CTA**
- LABIOS: "El link está abajo. Yo ya no lo cambio por nada." / "Pruébalo tú mismo."
- VOZ EN OFF: si el encuadre muestra producto en primer plano con la persona de fondo

---

## Coherencia Visual entre las 4 Escenas

1. Descripción de persona: idéntica palabra por palabra en los 4 prompts de imagen
2. Mismo entorno o paleta de colores consistente
3. Producto: misma descripción visual en todos los prompts donde aparece
4. Mismo seed base en Nano Banana
5. Estilo de cámara coherente entre escenas salvo cambio narrativo justificado

### Descripción de persona — plantilla
```
[género] [edad estimada], [tono de piel], [color y largo de cabello],
[ropa: color + tipo de prenda], [rasgo distintivo si hay en la referencia]
```

Ejemplo: `woman mid-20s, warm olive skin, long dark wavy hair, wearing oversized white linen shirt`

---

## Checklist antes de entregar el output

- [ ] Exactamente 4 escenas
- [ ] Guión completo listo para copiar y grabar
- [ ] Tipo de audio (VOZ EN OFF / LABIOS) definido para cada escena
- [ ] 4 prompts de imagen (solo START, con ajuste de expresión según tipo de audio)
- [ ] 4 prompts de vídeo Kling 3.0 (con lip sync si LABIOS, sin si VOZ EN OFF)
- [ ] Descripción de persona idéntica en los 4 prompts de imagen
- [ ] Todos los prompts en inglés
- [ ] Todos los prompts de vídeo terminan con `no audio, no music, no text overlay`
- [ ] Tabla de producción con orden de generación y montaje
