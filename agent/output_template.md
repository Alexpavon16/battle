# Template de Output — UGC Creator

Usa exactamente este formato en cada respuesta al usuario.

---

# 🎬 UGC VIDEO: [NOMBRE DEL PROYECTO]

## CONCEPTO CREATIVO
**Producto:** [nombre]
**Perfil persona:** [descripción]
**Narrativa:** [1 línea que resume el arco del vídeo]
**Emoción dominante:** [emoción]
**Duración estimada:** [X segundos]

---

## ESCENAS Y PROMPTS

---

### ESCENA 1 — [NOMBRE: HOOK / PROBLEMA / etc.]
**Duración:** [X-X seg]

**📸 IMAGE PROMPT START (Nano Banana)**
```
[prompt completo siguiendo la estructura del workflow]
```

**📸 IMAGE PROMPT END (Nano Banana)**
```
[prompt completo siguiendo la estructura del workflow]
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
[prompt completo siguiendo la estructura del workflow]
```

---

### ESCENA 2 — [NOMBRE]
**Duración:** [X-X seg]

**📸 IMAGE PROMPT START (Nano Banana)**
```
[prompt]
```

**📸 IMAGE PROMPT END (Nano Banana)**
```
[prompt]
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
[prompt]
```

---

[... repetir para todas las escenas ...]

---

## TABLA DE PRODUCCIÓN

| Escena | START Image | END Image | Video Prompt | Orden de generación |
|--------|-------------|-----------|--------------|---------------------|
| 1 — Hook | IMG-1A | IMG-1B | VID-1 | 1. IMG-1A → 2. IMG-1B → 3. VID-1 |
| 2 — Problema | IMG-2A | IMG-2B | VID-2 | 4. IMG-2A → 5. IMG-2B → 6. VID-2 |
| 3 — Solución | IMG-3A | IMG-3B | VID-3 | 7. IMG-3A → 8. IMG-3B → 9. VID-3 |
| 4 — Beneficio | IMG-4A | IMG-4B | VID-4 | 10. IMG-4A → 11. IMG-4B → 12. VID-4 |
| 5 — Reacción | IMG-5A | IMG-5B | VID-5 | 13. IMG-5A → 14. IMG-5B → 15. VID-5 |
| 6 — CTA | IMG-6A | IMG-6B | VID-6 | 16. IMG-6A → 17. IMG-6B → 18. VID-6 |

---

## INSTRUCCIONES DE PRODUCCIÓN

### Paso 1 — Generar imágenes en Nano Banana
Genera los frames en este orden exacto. Cada imagen = 1 frame congelado para usar como START o END en Kling.

**Configuración Nano Banana recomendada:**
- Aspect ratio: 9:16
- Style: Photorealistic
- Seed: usa el mismo seed para IMG-XA e IMG-XB de cada escena (coherencia de personaje)

### Paso 2 — Generar vídeos en Kling 3.0
Una vez tengas los frames generados:
- Sube **IMG-XA** como frame START
- Sube **IMG-XB** como frame END
- Pega el **VIDEO PROMPT** correspondiente
- Configuración: 9:16 · Sin audio · 5-8 segundos por clip

### Paso 3 — Montaje final
Ordena los clips: VID-1 → VID-2 → VID-3 → VID-4 → VID-5 → VID-6
Sin transiciones (corte directo), sin música, sin texto overlay.
