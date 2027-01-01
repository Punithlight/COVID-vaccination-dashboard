# 💉 COVID-19 Vaccination Dashboard

A full end-to-end data analytics project built with Python and an interactive dark-theme web dashboard.

![Dashboard Preview](outputs/charts/01_top10_countries.png)

---

## 🚀 Live Features

- 🌍 **Interactive World Map** — hover any country to see vaccination data
- 🔍 **Live Search** — search a country, map highlights it instantly
- 📊 **Animated Charts** — 5 charts draw from zero on every visit (purple neon theme)
- 💊 **Vaccine Explorer** — click any vaccine brand to see all countries using it
- 🌐 **4 Pages** — Home, Countries, Trends, Vaccines

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Data cleaning, analysis, chart generation |
| pandas | Data manipulation |
| numpy | Calculations |
| plotly | Interactive charts + world map |
| seaborn / matplotlib | Static chart generation |
| HTML / CSS / JS | Dashboard frontend |

---

## 📁 Project Structure

```
Project/
├── data/
│   ├── country_vaccinations.csv
│   └── country_vaccinations_by_manufacturer.csv
├── globe/
│   └── world_map.py
├── notebooks/
│   └── 01_data_cleaning.ipynb
├── outputs/
│   ├── charts/
│   ├── charts_data.js
│   ├── data.js
│   ├── country_latest_snapshot.csv
│   ├── monthly_by_country.csv
│   ├── vaccinations_clean.csv
│   └── dashboard.html
└── README.md
```

---

## ▶️ How to Run

**1. Install dependencies**
```bash
pip install pandas numpy matplotlib seaborn plotly
```

**2. Run the map generator**
```bash
python Project/globe/world_map.py
```

**3. Start local server**
```bash
python -m http.server 8000 --directory Project/outputs
```

**4. Open in browser**
```
http://localhost:8000/dashboard.html
```

---

## 📊 Dataset

- Source: [Kaggle — COVID-19 World Vaccination Progress](https://www.kaggle.com/datasets/gpreda/covid-world-vaccination-progress)
- 86,512 rows × 15 columns
- 223 countries
- Date range: Dec 2020 – Mar 2022

---

## 📈 Key Insights

- **China** leads in total doses (3.26B) but didn't report per-capita figures
- **121 countries** achieved 50%+ fully vaccinated coverage
- **Oxford/AstraZeneca** was used in the most countries (145+)
- **Japan & Vietnam** led in % fully vaccinated among large nations (~79%)

---

## 👤 Author

Built as a data analyst portfolio project to demonstrate:
- Real-world data cleaning & EDA
- Python data analysis pipeline
- Interactive dashboard design
- End-to-end project delivery
