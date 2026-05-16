# Yamuna River Water Quality Monitoring using Google Earth Engine and CPCB Data

## Project Overview

This project focuses on monitoring water quality conditions in a selected stretch of the Yamuna River using satellite imagery, Google Earth Engine (GEE), Python, and CPCB-based water quality parameters.

The project develops a simple geospatial workflow for extracting river water, detecting turbidity hotspots, classifying pollution intensity, and validating satellite-derived observations using ground-based CPCB water quality data.

Instead of covering the entire Yamuna River basin, this project focuses on the Yamuna River stretch near Mathura, Uttar Pradesh, making the workflow computationally efficient, easier to validate, and suitable for a resume-level geospatial portfolio project.

---

## Objectives

- Extract Yamuna River water body using Sentinel-2 imagery
- Calculate NDWI for water detection
- Calculate NDTI for turbidity indication
- Identify possible pollution hotspots
- Classify river water into low, medium, and high pollution zones
- Validate satellite-derived indices using CPCB water quality parameters
- Generate maps, graphs, and statistical outputs using Python

---

## Study Area

- Location: Mathura District, Uttar Pradesh, India
- River: Yamuna River
- Satellite Dataset: Sentinel-2 Surface Reflectance Harmonized
- Time Period: 2023

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Google Earth Engine | Remote sensing analysis |
| Sentinel-2 Imagery | Satellite data source |
| Python | Validation and analytics |
| Pandas | Data handling |
| Matplotlib | Graph generation |
| CPCB Data | Ground validation |
| VS Code | Development environment |
| GitHub | Project hosting |

---

## Methodology

### 1. Satellite Data Collection

Sentinel-2 Surface Reflectance imagery was collected from Google Earth Engine for the selected Yamuna River stretch.

### 2. NDWI Calculation

NDWI was calculated using Green and Near Infrared bands to extract water bodies.

NDWI Formula:

```text
NDWI = (Green - NIR) / (Green + NIR)
```

### 3. Water Body Extraction

A threshold-based masking technique was used to isolate water pixels from surrounding land areas.

### 4. NDTI Calculation

NDTI was calculated to identify possible turbidity and suspended sediment zones.

NDTI Formula:

```text
NDTI = (Red - Green) / (Red + Green)
```

Higher NDTI values may indicate relatively turbid or polluted water conditions.

### 5. Pollution Classification

The extracted river pixels were classified into:

- Low Pollution
- Medium Pollution
- High Pollution

based on NDTI thresholds.

### 6. CPCB Validation

Satellite-derived NDTI values were compared with CPCB water quality parameters such as:

- BOD (Biochemical Oxygen Demand)
- COD (Chemical Oxygen Demand)
- DO (Dissolved Oxygen)
- pH

using Python-based statistical analysis and visualization.

---

## Folder Structure

```text
Yamuna-Water-Quality-GEE/
│
├── README.md
│
├── gee_code
│   └── yamuna_mathura_monitoring.js
│
├── python
│   └── validation_analysis.py
│
├── data
│   └── cpcb_yamuna_mathura.csv
│
├── outputs
│   ├── ndti_vs_bod.png
│   ├── ndti_vs_do.png
│   ├── water_quality_risk_score.png
│   ├── water_quality_trends.png
│   ├── validated_pollution_results.csv
│   └── correlation_matrix.csv
│
└── screenshots
    ├── water_extraction.png
    ├── ndti_hotspots.png
    ├── pollution_class_map.png
    └── python_terminal_output.png
```

---

## Outputs Generated

### Google Earth Engine Outputs

- Sentinel-2 True Color Composite
- NDWI Water Extraction Map
- NDTI Turbidity Hotspot Map
- Pollution Classification Map

### Python Outputs

- NDTI vs BOD Validation Graph
- NDTI vs DO Validation Graph
- Water Quality Risk Score Graph
- Water Quality Trend Analysis
- Correlation Matrix
- Final Validated Pollution Dataset

---

## Sample Results

### Water Extraction

The NDWI-based extraction successfully isolated the Yamuna River and nearby water bodies from surrounding land regions.

### Turbidity Mapping

NDTI analysis highlighted possible turbidity zones and suspended sediment concentrations along selected river stretches.

### Validation

The validation graphs showed a positive relationship between satellite-derived NDTI values and CPCB BOD values, indicating that higher turbidity may correspond to poorer water quality conditions.

---

## Key Findings

- Satellite-derived spectral indices can provide preliminary insights into river water quality conditions.
- NDWI effectively extracted river water pixels from Sentinel-2 imagery.
- NDTI helped identify possible turbidity hotspots.
- Increasing NDTI values showed positive correlation with increasing BOD values.
- Python-based validation improved interpretation and statistical analysis.

---

## Limitations

- Satellite imagery cannot directly measure chemical pollutants.
- CPCB sample dataset used in this project is limited.
- Atmospheric and seasonal variations may affect spectral responses.
- The project provides preliminary environmental indicators rather than laboratory-grade measurements.

---

## Future Scope

- Integrate real-time CPCB/NWMP datasets
- Extend analysis for entire Delhi–Agra Yamuna stretch
- Add machine learning-based pollution prediction
- Develop interactive geospatial dashboard
- Add multi-temporal seasonal analysis
- Integrate additional indices such as MNDWI and NDCI

---

## Author

Bharti  
B.Tech Geoinformatics Engineering  
Netaji Subhas University of Technology (NSUT)
