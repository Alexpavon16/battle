# Template de Output — UGC Creator

Usa exactamente este formato en cada respuesta al usuario.

---

# 🎬 UGC VIDEO: [NOMBRE DEL PROYECTO]

## CONCEPTO CREATIVO
**Producto:** [nombre]
**Perfil persona:** [descripción extraída de la imagen de referencia]
**Narrativa:** [1 línea que resume el arco del vídeo]
**Emoción dominante:** [emoción]
**Duración estimada:** [X segundos]

---

## ESCENAS Y PROMPTS

---

### ESCENA 1 — HOOK
**Duración:** 0-8 seg

**📸 IMAGE PROMPT START (Nano Banana)**
```
[prompt completo siguiendo la estructura del workflow]
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
[prompt completo siguiendo la estructura del workflow]
```

---

### ESCENA 2 — PROBLEMA
**Duración:** 8-17 seg

**📸 IMAGE PROMPT START (Nano Banana)**
```
[prompt completo siguiendo la estructura del workflow]
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
[prompt completo siguiendo la estructura del workflow]
```

---

### ESCENA 3 — SOLUCIÓN + BENEFICIO
**Duración:** 17-26 seg

**📸 IMAGE PROMPT START (Nano Banana)**
```
[prompt completo siguiendo la estructura del workflow]
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
[prompt completo siguiendo la estructura del workflow]
```

---

### ESCENA 4 — CTA
**Duración:** 26-35 seg

**📸 IMAGE PROMPT START (Nano Banana)**
```
[prompt completo siguiendo la estructura del workflow]
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
[prompt completo siguiendo la estructura del workflow]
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

### Paso 1 — Generar imágenes en Nano Banana (4 imágenes)
Genera los 4 frames en el orden de la tabla. Cada imagen = 1 frame START que Kling animará.

**Configuración Nano Banana recomendada:**
- Aspect ratio: 9:16
- Style: Photorealistic
- Usa el mismo seed base para los 4 prompts y varía ligeramente para coherencia de personaje

### Paso 2 — Generar vídeos en Kling 3.0 (4 vídeos)
Para cada escena, escena por escena:
- Sube **IMG-X** como frame START (solo START, sin END)
- Pega el **VIDEO PROMPT** correspondiente
- Configuración: 9:16 · 7-9 seg · Sin audio

### Paso 3 — Montaje final
Ordena los clips: VID-1 → VID-2 → VID-3 → VID-4
Corte directo entre clips. Sin transiciones. Sin audio. Sin texto overlay.
