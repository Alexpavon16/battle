# Pflege Planer — Amazon KDP Generator

Generates a print-ready **undated German nursing planner** (low-content book)
for Amazon KDP (Amazon.de). All files are produced by a single Python script.

---

## Output files

| File | Description |
|---|---|
| `output/pflege_planer_interior.pdf` | 140-page interior, 6×9 in, color |
| `output/pflege_planer_cover.pdf` | Full-wrap cover, 12.5786×9.25 in |

---

## Quick start

```bash
# 1. Install dependencies (one-time)
pip install reportlab

# 2. Generate both files
python3 generate_planner.py

# 3. Optional flags
python3 generate_planner.py --interior-only   # interior only
python3 generate_planner.py --cover-only      # cover only
python3 generate_planner.py --test            # render QA preview PDFs
```

Fonts (Montserrat + Pacifico) are downloaded automatically on first run
into the `fonts/` folder.

---

## Book specs

| Property | Value |
|---|---|
| Trim size | 6" × 9" (15.24 × 22.86 cm) |
| Pages | 140 (even) |
| Interior | Color printing, white paper |
| Spine width | 0.3286" (8.35 mm) — 140 pp × 0.002347" |
| Bleed | 0.125" on all sides |
| Cover (full wrap) | 12.5786" × 9.25" (319.50 × 234.95 mm) |
| Fonts | Montserrat Regular/Bold + Pacifico (script) |
| Language | German |

---

## Interior structure

| Pages | Section |
|---|---|
| 1 | Portadilla (Title page) |
| 2 | Persönliche Daten |
| 3 | Wie du diesen Planer nutzen kannst |
| 4–123 | 60 weekly spreads (undated) |
| 124–129 | Fortbildungen & Kurse |
| 130–131 | Wichtige Telefonnummern |
| 132–140 | Notizen (lines + dot-grid) |

### Weekly spread (2 pages)

**Left page — Schichtplan**
- "Woche: ___" header in Pacifico script
- Shift table: Tag · Frühdienst · Spätdienst · Nachtdienst · Stunden · Bemerkungen
- Weekend rows (Samstag/Sonntag) tinted in soft mauve
- Stunden-Gesamt and Wochenziel summary fields

**Right page — Patienten / Aufgaben / Notizen**
- Patientenliste (8 rows): Patient · Zimmer · Diagnose/Schwerpunkt · Bes. Hinweise
- Wichtige Aufgaben: 7 checkboxes with writing lines
- Notizen: Pacifico heading + ruled lines to bottom margin

---

## Color palette

| Name | Hex | Usage |
|---|---|---|
| Dusty rose | `#EACBCA` | Headers, top bands |
| Warm beige | `#F2E6D4` | Feature boxes, accents |
| Soft mauve | `#DCC8DE` | Patient table, Fortbildungen |
| Warm gray | `#DEDAD8` | Light fills |
| Near-black | `#2D2A28` | All body text |

---

## KDP upload steps

1. Log in to [kdp.amazon.com](https://kdp.amazon.com)
2. **Create** → Paperback
3. **Manuscript** → Upload `pflege_planer_interior.pdf`
   - Trim size: **6 × 9 inches**
   - Interior: **Color**
   - Paper: **White**
4. **Cover** → Upload a cover → Upload `pflege_planer_cover.pdf`
   - Select **Full cover (PDF)** upload option
5. Verify spine width in KDP Cover Calculator:
   `140 pages × 0.002347" = 0.3286"` ✓

> **Note:** KDP will display a preview after upload. Check that the
> spine text is centred and no content falls outside the safe zone
> (0.25" from trim edges on all sides).