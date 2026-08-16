# Moon Phase Calculator

A Python desktop application that calculates and displays Moon phases for any date, using astronomical computations from Astropy — with both a full GUI and a lightweight console version.

![Example output](example_output.png)

*This project demonstrates building a complete, usable application (not just a script): a GUI with a date picker and keyboard shortcuts, real astronomical calculations, image-based visual output, and error handling — the same skills used to build small internal tools or client-facing utilities.*

---

## Features

- **Calculate moon phase for any date** (past, present, or future)
- **Display moon phase information**, including:
  - Phase name (New Moon, Waxing Crescent, First Quarter, etc.)
  - Illumination percentage
  - Phase angle
  - Moon age in days
- **Visual moon representation** showing the current phase
- **User-friendly GUI** with a calendar date picker
- **Keyboard shortcuts** for quick navigation
- **Console version** for lightweight use

## Installation

```bash
pip install astropy numpy pillow matplotlib PySide6
```

## File Structure

```
moon_phase_project/
│
├── moon_phase_calculator.py    # Core calculation logic
├── moon_phase_gui.py           # PySide6 GUI interface
├── img_moon/                   # Moon phase images
│   ├── new_moon.png
│   ├── waxing_crescent.png
│   ├── first_quarter.png
│   ├── waxing_gibbous.png
│   ├── full_moon.png
│   ├── waning_gibbous.png
│   ├── third_quarter.png
│   └── waning_crescent.png
└── README.md
```

## Usage

### GUI Application (recommended)

```bash
python moon_phase_gui.py
```

**GUI features:**
- **Date selection:** click the calendar icon to choose any date
- **"Today" button:** quick view of the current moon phase
- **"Calculate Phase" button:** calculate the phase for the selected date
- **Visual display:** moon phase image (falls back to text if unavailable)
- **Information panel:** displays all moon data

**Keyboard shortcuts:**
- `T` — show today's phase
- `Enter` — calculate phase for the selected date
- `Escape` — exit application

### Console version

```bash
python moon_phase_calculator.py
```

Menu options: get today's phase, get the phase for a specific date (`YYYY-MM-DD`), or exit.

## How It Works

1. **Position calculation:** uses `astropy` to get Sun and Moon positions
2. **Phase angle:** calculates the angular separation between Sun and Moon
3. **Illumination:** computes the visible illuminated percentage
4. **Phase name:** determined from the moon's age (0–29 days), e.g. New Moon (0–1 days), Full Moon (14.8–15.8 days), etc.

## Example Output

```
==================================================
MOON PHASE CALCULATOR
==================================================
Date: 2026-04-27
Phase: Waxing Gibbous
Illumination: 72.3%
Phase angle: 43.7°
Moon age: 10.5 days
```

## Validation

The calculator was validated against independent lunar phase references, including TimeAndDate, MoonCalc, and StarDate. Phase names matched consistently; illumination percentages showed only small numerical differences explained by differences in ephemerides and reference times.

## Troubleshooting

| Issue | Solution |
|---|---|
| "Image not found" warning | Create the `img_moon/` folder and add moon phase images, or ignore — text display still works |
| Astropy data download errors | Ensure an internet connection on first run (downloads ephemeris data) |
| Date format errors | Always use `YYYY-MM-DD` in the console version |
| PySide6 import error | Run `pip install PySide6` again |

---

**Enjoy exploring the moon phases!**
