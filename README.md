# Placement Skill Gap Analytics Dashboard

An interactive Streamlit dashboard that analyzes placement readiness by identifying skill gaps across technical and soft skills. The application provides visual insights and personalized recommendations to help students improve employability.

---

## Features

- Interactive Dashboard
- Placement Readiness Metrics
- Department Filters
- Skill Gap Analysis
- Recommendation Engine
- Student Performance Table
- Plotly Visualizations
- Render Deployment Ready

---

## Tech Stack

- Python
- Streamlit
- Pandas
- Plotly

---

## Folder Structure

```text
placement_skill_gap_dashboard/
│
├── app.py
├── requirements.txt
├── runtime.txt
├── Procfile
├── render.yaml
├── README.md
│
├── data/
│   └── placement_data.csv
│
├── assets/
│   ├── dashboard.png
│   └── analytics.png
```

---

## Installation

```bash
git clone <repository-url>

cd placement_skill_gap_dashboard

pip install -r requirements.txt

streamlit run app.py
```

---

## Deployment

This project is fully compatible with Render.

Runtime:

```
python-3.11.9
```

Start Command:

```
streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

---

## Dashboard Preview

### Main Dashboard

Replace with your screenshot.

```
assets/dashboard.png
```

### Skill Gap Analytics

Replace with your screenshot.

```
assets/analytics.png
```

---

## Future Improvements

- Machine Learning based Placement Prediction
- Resume Score Analysis
- Company-wise Skill Mapping
- AI Recommendation Engine
- Export Reports

---

## Author

Dharani 