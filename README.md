# Automated Building Layout Generator

<p align="center">
  <img src="layout_1.png" alt="Generated building layout sample" width="760">
</p>

<p align="center">
  <strong>A rule-aware spatial design tool built with Python, Flask, and Canvas.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Flask-Web%20App-black" alt="Flask Web App">
</p>

---

## ✨ What It Does

The generator explores randomized building arrangements on a **200 m × 140 m** site while enforcing geometric constraints. It produces multiple valid layouts and presents them through an interactive browser dashboard or as PNG files from the command line.

## 🚀 Highlights

- **Rule-aware generation** — every candidate is checked before it is accepted
- **Three layout options** — generate and switch between multiple compliant designs
- **Interactive dashboard** — view tower counts, built area, and validation status
- **CLI export** — save three annotated layout images without starting a server
- **Responsive interface** — works across desktop, tablet, and mobile screens

## 📐 Implemented Rules

| Rule | Requirement |
|---|---|
| Site boundary | Buildings stay inside the 200 m × 140 m site |
| Boundary setback | 10 m clear strip around the site |
| Building separation | At least 15 m edge-to-edge between towers |
| Central plaza | 40 m × 40 m plaza remains clear |
| Neighbour-mix | Every Tower A has a Tower B within 60 m |
| Tower mix | Each generated layout includes both tower types |

## 🧰 Tech Stack

- **Python** — layout generation and validation
- **Flask** — API and web serving
- **Matplotlib** — CLI PNG visualization
- **HTML/CSS/JavaScript** — interactive Canvas dashboard
- **Gunicorn** — production-ready deployment server

## ⚡ Quick Start

### 1. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Start the web app

```bash
python app.py
```

Open <http://127.0.0.1:5000> and select **Generate New Layouts**.

### 3. Generate PNGs from the CLI

```bash
python layout_generator.py
```

The command creates `layout_1.png`, `layout_2.png`, and `layout_3.png` in the project directory.

## 🗂️ Project Structure

```text
layout-generator-main/
├── app.py                 # Flask routes and API response
├── layout_generator.py    # Geometry rules and layout generation
├── templates/
│   └── index.html         # Dashboard markup
├── static/
│   ├── script.js          # Canvas rendering and interactions
│   └── style.css          # Responsive dashboard styling
├── layout_1.png           # Example generated layout
├── requirements.txt       # Python dependencies
└── Procfile               # Gunicorn deployment entry point
```

## 🔧 Configuration

Core dimensions and constraints live near the top of `layout_generator.py`:

```python
SITE_WIDTH = 200
SITE_HEIGHT = 140
BOUNDARY_SETBACK = 10
MIN_BUILDING_DISTANCE = 15
PLAZA_SIZE = 40
NEIGHBOUR_MIX_DISTANCE = 60
```

## ✅ Validation

The generator validates the complete layout before returning it:

1. Every building remains within the setback boundary
2. No building intersects the central plaza
3. Every building pair respects the minimum separation
4. Both Tower A and Tower B appear
5. Every Tower A has a Tower B within 60 m

## 🤝 Contributing

1. Create a feature branch
2. Keep geometry changes in `layout_generator.py`
3. Verify generation with both the web app and CLI
4. Submit a focused pull request

---

<p align="center">Built for automated architectural exploration.</p>
