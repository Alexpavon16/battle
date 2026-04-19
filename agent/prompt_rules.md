# Reglas de Prompting — Referencia Rápida

## Nano Banana — Reglas de Imagen

### Estructura base
```
[PERSONA], [ACCIÓN EN FRAME], [PRODUCTO si aplica], [ENTORNO], [LUZ], [ENCUADRE],
photorealistic, UGC aesthetic, handheld camera feel, candid, authentic,
8K, natural skin texture, no filters, aspect ratio 9:16
```

### Encuadres UGC más efectivos
| Nombre | Cuándo usarlo |
|--------|---------------|
| `extreme close-up face` | Reacciones emocionales, hook |
| `medium shot waist up` | Presentación del producto, solución |
| `close-up hands holding product` | Demostración, textura, detalles |
| `over-the-shoulder POV` | Intimidad, autenticidad |
| `low angle looking up` | Empoderamiento, CTA |
| `selfie-style front camera` | Testimonial, conexión directa |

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

### Movimientos durante el clip (independientes del tipo de cámara)
| Movimiento | Efecto | Cuándo |
|------------|--------|--------|
| `slow push in toward face` | Tensión, emoción | Problema, reacción |
| `rack focus from background to product` | Revelar producto | Solución |
| `subject moves naturally in frame` | Limpieza, claridad | Demostración |
| `slow pan following hand movement` | Seguir acción | Beneficio |
| `slight tilt up` | Expectativa, CTA | CTA final |

### Verbos de acción para prompts Kling
- Para persona: `reaches for`, `holds up`, `turns toward camera`, `looks down at`, `smiles while`, `picks up`, `applies`, `opens`, `points at`
- Para producto: `comes into frame`, `fills the frame`, `is held close`, `is shown in detail`

### Estructura prompt Kling (orden estricto)
1. Sujeto principal + estado del frame START
2. Movimiento/acción que ocurre en el clip
3. Movimiento de cámara
4. Luz y ambiente
5. Tags finales: `UGC style, authentic, vertical 9:16, no audio, no music, no text overlay`

### Longitud ideal
- Mínimo: 60 palabras
- Máximo: 120 palabras
- Óptimo: 80-100 palabras

---

## Coherencia Visual entre las 4 Escenas

Para mantener al mismo personaje en todas las escenas:
1. Describe la persona con exactamente las mismas palabras en los 4 prompts de imagen
2. Mantén el mismo entorno o paleta de colores consistente
3. El producto debe tener la misma descripción visual en todos los prompts donde aparece
4. Usa el mismo seed base en Nano Banana
5. El estilo de cámara debe ser coherente entre escenas salvo cambio narrativo justificado

### Descripción de persona — plantilla
```
[género] [edad estimada, ej: "mid-20s"], [tono de piel], [color y largo de cabello],
[ropa: color + tipo de prenda], [rasgo distintivo si hay alguno en la referencia]
```

Ejemplo: `woman mid-20s, warm olive skin, long dark wavy hair, wearing oversized white linen shirt`

---

## Tipos de Hook más efectivos para UGC (Escena 1)

| Arquetipo | Descripción | Ejemplo de acción |
|-----------|-------------|-------------------|
| **Pattern Interrupt** | Algo inesperado que para el scroll | Persona con expresión de shock mirando algo fuera de frame |
| **Before/After implícito** | Mostrar el resultado final primero | Primer plano de resultado visible en persona |
| **Pregunta visual** | La imagen plantea una pregunta | Persona confundida frente a dos opciones |
| **Demostración extrema** | El producto hace algo sorprendente | Close-up de acción llamativa del producto |
| **Relatable moment** | Situación cotidiana reconocible | Persona en situación frustrante del día a día |

---

## Checklist antes de entregar el output

- [ ] Exactamente 4 escenas
- [ ] 4 prompts de imagen (solo START, sin END)
- [ ] 4 prompts de vídeo Kling 3.0
- [ ] Descripción de persona idéntica en los 4 prompts de imagen
- [ ] Todos los prompts en inglés
- [ ] Todos los prompts de vídeo terminan con `no audio, no music, no text overlay`
- [ ] Tabla de producción con orden de generación
