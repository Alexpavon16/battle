# Reglas de Prompting — Referencia Rápida

## Nano Banana — Reglas de Imagen

### Estructura base
```
[PERSONA], [ACCIÓN EN FRAME], [PRODUCTO], [ENTORNO], [LUZ], [ENCUADRE], photorealistic UGC aesthetic, handheld camera feel, candid moment, 8K, natural skin texture, no filters, 9:16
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

### Movimientos de cámara recomendados
| Movimiento | Efecto | Cuándo |
|------------|--------|--------|
| `subtle handheld shake` | Autenticidad máxima | Hook, reacción |
| `slow push in toward face` | Tensión, emoción | Problema, reacción |
| `rack focus from background to product` | Revelar producto | Solución |
| `static camera, subject moves` | Limpieza, claridad | Demostración |
| `slow pan following hand movement` | Seguir acción | Beneficio |
| `slight tilt up` | Expectativa, CTA | CTA final |

### Verbos de acción para prompts Kling
- Para persona: `reaches for`, `holds up`, `turns toward camera`, `looks down at`, `smiles while`, `picks up`, `applies`, `opens`
- Para producto: `is revealed`, `comes into frame`, `fills the frame`, `is held close`, `is shown in detail`

### Estructura prompt Kling (orden estricto)
1. Sujeto principal + acción de inicio
2. Transición / movimiento central
3. Estado final del frame
4. Movimiento de cámara
5. Luz y ambiente
6. Tags de estilo: `UGC style, authentic, vertical 9:16, no audio, no music, no text`

### Longitud ideal
- Mínimo: 50 palabras
- Máximo: 120 palabras
- Óptimo: 80-100 palabras

---

## Coherencia Visual entre Escenas

Para mantener al mismo personaje en todas las escenas:
1. Describe la persona con exactamente las mismas palabras en los 12 prompts de imagen
2. Mantén el mismo entorno o usa una paleta de colores consistente
3. El producto debe tener la misma descripción visual en todos los prompts
4. Usa el mismo seed en Nano Banana para las imágenes de la misma escena

### Descripción de persona — plantilla
```
[género] [edad estimada, ej: "mid-20s"], [tono de piel], [color y largo de cabello], 
[ropa: color + tipo de prenda], [rasgo distintivo si hay alguno en la referencia]
```

Ejemplo: `woman mid-20s, warm olive skin, long dark wavy hair, wearing oversized white linen shirt`

---

## Tipos de Hook más efectivos para UGC

Usa estos arquetipos para la Escena 1:

| Arquetipo | Descripción | Ejemplo de acción |
|-----------|-------------|-------------------|
| **Pattern Interrupt** | Algo inesperado que para el scroll | Persona con expresión de shock mirando algo fuera de frame |
| **Before/After implícito** | Mostrar el resultado final primero | Primer plano de resultado visible en persona |
| **Pregunta visual** | La imagen plantea una pregunta | Persona confundida frente a dos opciones |
| **Demostración extrema** | El producto hace algo sorprendente | Close-up de acción llamativa del producto |
| **Relatable moment** | Situación cotidiana con la que todos se identifican | Persona en situación frustrante reconocible |
