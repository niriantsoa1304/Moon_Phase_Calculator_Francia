# Moon Phase Calculator 

## Overview
A Python desktop application that calculates and displays Moon phases for any date, using astronomical computations provided by Astropy.

## Features
- **Calculate moon phase for any date** (past, present, or future)
- **Display moon phase information** including:
  - Phase name (New Moon, Waxing Crescent, First Quarter, etc.)
  - Illumination percentage
  - Phase angle
  - Moon age in days
- **Visual moon representation** showing current phase
- **User-friendly GUI** with calendar date picker
- **Keyboard shortcuts** for quick navigation
- **Console version** for lightweight use

## Installation

### Required Packages
```bash
pip install astropy numpy pillow matplotlib PySide6
```

## File Structure
```
moon_phase_project/
│
├── moon_phase_calculator.py    # Core calculation logic
├── moon_phase_gui.py           # PySide6 GUI interface
├── img_moon/                   # Moon phase images folder
│   ├── new_moon.png
│   ├── waxing_crescent.png
│   ├── first_quarter.png
│   ├── waxing_gibbous.png
│   ├── full_moon.png
│   ├── waning_gibbous.png
│   ├── third_quarter.png
│   └── waning_crescent.png
└── README.md                   # This file
```

## Usage

### GUI Application (Recommended)
```bash
python moon_phase_gui.py
```

**GUI Features:**
- **Date Selection:** Click the calendar icon to choose any date
- **"Today" Button:** Quick view of current moon phase
- **"Calculate Phase" Button:** Calculate phase for selected date
- **Visual Display:** Moon phase image (if available) or text representation
- **Information Panel:** Displays all moon data

**Keyboard Shortcuts (GUI):**
- `T` - Show today's phase
- `Enter` - Calculate phase for selected date
- `Escape` - Exit application

### Console Version
```bash
python moon_phase_calculator.py
```

**Console Menu Options:**
1. Get today's moon phase
2. Get moon phase for specific date (YYYY-MM-DD)
3. Exit

## Moon Phase Images

The application looks for moon phase images in the `img_moon/` folder. If images are not found, the GUI will display text instead.

### Image Requirements:
- Format: PNG recommended
- Location: `img_moon/` subdirectory
- Naming convention:
  - `new_moon.png`
  - `waxing_crescent.png`
  - `first_quarter.png`
  - `waxing_gibbous.png`
  - `full_moon.png`
  - `waning_gibbous.png`
  - `third_quarter.png`
  - `waning_crescent.png`

You can download moon phase images or create your own. The application will work without images (text fallback).

## How It Works

The calculator uses astronomical algorithms to determine moon phases:

1. **Position Calculation:** Uses `astropy` to get Sun and Moon positions
2. **Phase Angle:** Calculates angular separation between Sun and Moon
3. **Illumination:** Computes visible illuminated percentage
4. **Phase Name:** Determines phase based on moon age

### Phase Mapping (based on moon age in days):
The following phase ranges are approximate and are based on the computed lunar age.
- New Moon: 0-1 days
- Waxing Crescent: 1-7.4 days
- First Quarter: 7.4-8.4 days
- Waxing Gibbous: 8.4-14.8 days
- Full Moon: 14.8-15.8 days
- Waning Gibbous: 15.8-22.1 days
- Last Quarter: 22.1-23.1 days
- Waning Crescent: 23.1-29 days

## Example Output

### GUI Display:
```
Phase: Waxing Gibbous
Illumination: 72.3%
Phase Angle: 43.7°
Moon Age: 10.5 days
```

### Console Output:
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

## Troubleshooting

### Common Issues:

1. **"Image not found" warning**
   - Solution: Create `img_moon/` folder and add moon phase images, or ignore (text display works)

2. **Astropy data download errors**
   - Solution: Ensure internet connection for first run (downloads ephemeris data)

3. **Date format errors**
   - Solution: Always use YYYY-MM-DD format in console version

4. **PySide6 import error**
   - Solution: Run `pip install PySide6` again

## Accuracy Notes

## Validation

The calculator was validated against several independent lunar phase references, including TimeandDate, MoonCalc, and StarDate.

The calculated phase names were consistent with these references, while the illumination percentages showed only small numerical differences that can be explained by differences in ephemerides and reference times.

---

**Enjoy exploring the moon phases!**
