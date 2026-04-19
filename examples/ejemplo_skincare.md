# Ejemplo Completo — Producto Skincare

**Input del usuario:**
> "Créame un vídeo de una crema hidratante para piel seca con una chica de unos 25 años, piel morena, pelo rizado corto"

---

# 🎬 UGC VIDEO: HYDRA CREAM — SKIN TRANSFORMATION

## CONCEPTO CREATIVO
**Producto:** Crema hidratante (bote blanco con tapa dorada, 50ml)
**Perfil persona:** Mujer ~25 años, piel morena media, cabello rizado corto negro, ropa casual gris
**Narrativa:** De la frustración por la piel seca al descubrimiento y resultado visible de la crema
**Emoción dominante:** Alivio → Confianza
**Duración estimada:** 33 segundos

---

## ESCENAS Y PROMPTS

---

### ESCENA 1 — HOOK
**Duración:** 0-8 seg

**📸 IMAGE PROMPT START (Nano Banana)**
```
woman mid-20s, medium brown skin, short natural curly black hair, wearing grey oversized t-shirt,
looking directly into camera with sudden surprised expression, hand raised toward cheek,
bathroom setting, vanity mirror visible in background, warm overhead bathroom light,
extreme close-up face and shoulders, photorealistic, UGC aesthetic, candid, authentic,
8K, natural skin texture showing slight dryness on cheeks, no filters, aspect ratio 9:16
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
Woman mid-20s with medium brown skin and short natural curly black hair wearing grey oversized t-shirt
stares directly into camera with surprised expression, then slowly raises hand to touch her cheek,
eyes widening as she notices the dryness of her skin. Subtle movement, naturalistic pace.
Warm bathroom vanity light. Camera stays static while subject moves naturally.
UGC style, authentic, vertical 9:16, no audio, no music, no text overlay
```

---

### ESCENA 2 — PROBLEMA
**Duración:** 8-17 seg

**📸 IMAGE PROMPT START (Nano Banana)**
```
woman mid-20s, medium brown skin, short natural curly black hair, wearing grey oversized t-shirt,
holding her forearm up toward camera with frustrated expression, examining dry skin patches,
bathroom setting with soft natural window light from left,
medium shot waist up, photorealistic, UGC aesthetic, candid, authentic,
8K, natural skin texture with visible dry rough areas on forearm, no filters, aspect ratio 9:16
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
Woman mid-20s with medium brown skin holds her forearm up toward camera with a frustrated look,
slowly turning her arm to examine the dry skin patches as the camera gently pushes in
to reveal the close-up texture of the rough dry skin on her forearm.
Slow push in rack focus. Natural window light from left side.
UGC style, authentic problem reveal, vertical 9:16, no audio, no music, no text overlay
```

---

### ESCENA 3 — SOLUCIÓN + BENEFICIO
**Duración:** 17-26 seg

**📸 IMAGE PROMPT START (Nano Banana)**
```
woman mid-20s, medium brown skin, short natural curly black hair, wearing grey oversized t-shirt,
holding white cream jar with gold lid 50ml in both hands, looking at it with curious interested expression,
bathroom counter with products in background, warm bathroom light,
medium shot waist up product centered in frame, photorealistic, UGC aesthetic, candid, authentic,
8K, product label clearly visible, no filters, aspect ratio 9:16
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
Woman mid-20s with medium brown skin opens the white cream jar with gold lid, dips her finger in
and applies the white cream to her forearm with slow circular motions, then pauses and looks down
at her skin with a surprised and satisfied expression as the cream absorbs.
Camera pans slowly from jar to forearm application. Warm bathroom light.
UGC style, authentic product use, vertical 9:16, no audio, no music, no text overlay
```

---

### ESCENA 4 — CTA
**Duración:** 26-35 seg

**📸 IMAGE PROMPT START (Nano Banana)**
```
woman mid-20s, medium brown skin, short natural curly black hair, wearing grey oversized t-shirt,
holding white cream jar with gold lid 50ml at chest level, looking directly into camera,
confident genuine smile, clean soft bathroom background, warm light,
medium shot waist up product prominently displayed, photorealistic, UGC aesthetic, candid, authentic,
8K, no filters, aspect ratio 9:16
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
Woman mid-20s with medium brown skin looks confidently into camera holding white cream jar with gold lid,
then raises her other hand to point directly at the product with a big genuine smile and slight nod,
maintaining direct eye contact with the lens throughout.
Camera stays static. Warm bathroom light. Natural steady frame.
UGC style, direct CTA, vertical 9:16, no audio, no music, no text overlay
```

---

## TABLA DE PRODUCCIÓN

| Escena | Image START | Video Prompt | Orden de generación |
|--------|-------------|--------------|---------------------|
| 1 — Hook | IMG-1 | VID-1 | 1. Genera IMG-1 → 2. Sube como START en Kling → 3. Genera VID-1 |
| 2 — Problema | IMG-2 | VID-2 | 4. Genera IMG-2 → 5. Sube como START en Kling → 6. Genera VID-2 |
| 3 — Solución + Beneficio | IMG-3 | VID-3 | 7. Genera IMG-3 → 8. Sube como START en Kling → 9. Genera VID-3 |
| 4 — CTA | IMG-4 | VID-4 | 10. Genera IMG-4 → 11. Sube como START en Kling → 12. Genera VID-4 |

---

## INSTRUCCIONES DE PRODUCCIÓN

### Paso 1 — Nano Banana (4 imágenes)
Genera los 4 frames en el orden de la tabla. Usa el mismo seed base para coherencia de personaje.
- Aspect ratio: 9:16 · Style: Photorealistic

### Paso 2 — Kling 3.0 (4 vídeos)
- Sube IMG-X como frame START (solo START)
- Pega el VIDEO PROMPT correspondiente
- Configuración: 9:16 · 7-9 seg · Sin audio

### Paso 3 — Montaje
VID-1 → VID-2 → VID-3 → VID-4
Corte directo. Sin transiciones. Sin audio. Sin texto.
