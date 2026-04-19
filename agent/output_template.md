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

## GUIÓN COMPLETO
> Copia este texto para grabar el audio en una sola toma o por partes. Las marcas [E1], [E2], [E3], [E4] indican en qué momento del vídeo va cada frase.

```
[E1 — VOZ EN OFF / LABIOS]
"[texto de la escena 1]"

[E2 — VOZ EN OFF / LABIOS]
"[texto de la escena 2]"

[E3 — VOZ EN OFF / LABIOS]
"[texto de la escena 3]"

[E4 — LABIOS / VOZ EN OFF]
"[texto de la escena 4]"
```

---

## ESCENAS Y PROMPTS

---

### ESCENA 1 — HOOK
**Duración:** 0-8 seg

**🎙️ AUDIO**
- **Tipo:** VOZ EN OFF / LABIOS
- **Texto:** "[frase exacta]"
- **Palabras:** [N] | **Duración estimada:** [X seg]
- **Nota de montaje:** [instrucción — ej: "añadir voiceover sobre el clip en montaje" / "sincronizar audio con movimiento de labios en Kling"]

**📸 IMAGE PROMPT START (Nano Banana)**
```
[prompt completo — si LABIOS incluir: mouth slightly open, natural speaking expression]
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
[prompt completo — si LABIOS incluir: mouth moving naturally as if speaking, lips articulating words, realistic speech animation]
```

---

### ESCENA 2 — PROBLEMA
**Duración:** 8-17 seg

**🎙️ AUDIO**
- **Tipo:** VOZ EN OFF / LABIOS
- **Texto:** "[frase exacta]"
- **Palabras:** [N] | **Duración estimada:** [X seg]
- **Nota de montaje:** [instrucción]

**📸 IMAGE PROMPT START (Nano Banana)**
```
[prompt completo]
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
[prompt completo]
```

---

### ESCENA 3 — SOLUCIÓN + BENEFICIO
**Duración:** 17-26 seg

**🎙️ AUDIO**
- **Tipo:** VOZ EN OFF / LABIOS
- **Texto:** "[frase exacta]"
- **Palabras:** [N] | **Duración estimada:** [X seg]
- **Nota de montaje:** [instrucción]

**📸 IMAGE PROMPT START (Nano Banana)**
```
[prompt completo]
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
[prompt completo]
```

---

### ESCENA 4 — CTA
**Duración:** 26-35 seg

**🎙️ AUDIO**
- **Tipo:** LABIOS
- **Texto:** "[frase exacta]"
- **Palabras:** [N] | **Duración estimada:** [X seg]
- **Nota de montaje:** [instrucción]

**📸 IMAGE PROMPT START (Nano Banana)**
```
[prompt completo — incluir: mouth slightly open, natural speaking expression]
```

**🎥 VIDEO PROMPT (Kling 3.0)**
```
[prompt completo — incluir: mouth moving naturally as if speaking, lips articulating words, realistic speech animation]
```

---

## TABLA DE PRODUCCIÓN

| Escena | Tipo audio | Image START | Video Prompt | Orden de generación |
|--------|------------|-------------|--------------|---------------------|
| 1 — Hook | [VOZ/LABIOS] | IMG-1 | VID-1 | 1. IMG-1 → 2. VID-1 → 3. Grabar/añadir audio E1 |
| 2 — Problema | [VOZ/LABIOS] | IMG-2 | VID-2 | 4. IMG-2 → 5. VID-2 → 6. Grabar/añadir audio E2 |
| 3 — Solución + Beneficio | [VOZ/LABIOS] | IMG-3 | VID-3 | 7. IMG-3 → 8. VID-3 → 9. Grabar/añadir audio E3 |
| 4 — CTA | LABIOS | IMG-4 | VID-4 | 10. IMG-4 → 11. VID-4 → 12. Sincronizar audio E4 |

---

## INSTRUCCIONES DE PRODUCCIÓN

### Paso 1 — Generar imágenes en Nano Banana (4 imágenes)
Genera los 4 frames en el orden de la tabla.
- Aspect ratio: 9:16 · Style: Photorealistic
- Mismo seed base para coherencia de personaje

### Paso 2 — Generar vídeos en Kling 3.0 (4 vídeos)
- Sube IMG-X como frame START (solo START, sin END)
- Pega el VIDEO PROMPT correspondiente
- Configuración: 9:16 · 7-9 seg · Sin audio de Kling

### Paso 3 — Grabar el audio
- Opción A: Graba el guión completo de una vez y córtalo en montaje
- Opción B: Graba escena por escena respetando los tiempos indicados
- Para escenas LABIOS: el audio debe coincidir en duración con el clip de Kling

### Paso 4 — Montaje final
1. Ordena: VID-1 → VID-2 → VID-3 → VID-4 (corte directo, sin transiciones)
2. Escenas VOZ EN OFF: coloca el audio sobre el clip correspondiente
3. Escenas LABIOS: sincroniza el audio con el movimiento de labios del clip
4. Sin música de fondo. Sin texto overlay.
