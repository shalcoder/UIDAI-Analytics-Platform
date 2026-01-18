# UIDAI Analytics Platform - AadhaarPulse Framework
## Data Hackathon 2026 Submission

### 📁 Project Structure

```
E:\aadhar\files\
├── submission/              # Main deliverables for hackathon
│   ├── AadhaarPulse_Official_Report.md    # Complete PDF submission report
│   ├── aadhaar_pulse_analysis.ipynb       # Main analysis notebook
│   ├── walkthrough.md                      # Executive summary
│   ├── README.md                           # Project documentation
│   └── requirements.txt                    # Python dependencies
│
├── dashboard/              # Interactive web dashboard
│   ├── dashboard_app.py                    # Streamlit application
│   └── requirements.txt                    # Dashboard dependencies
│
├── visualizations/         # Generated chart images
│   ├── viz_migration_proxy.png
│   ├── viz_saturation_distribution.png
│   ├── viz_anomaly_detection.png
│   └── viz_strategic_segmentation.png
│
├── data/                   # Dataset directory (reference only)
│   └── README.md                           # Data location info
│
└── docs/                   # Documentation
    └── SUBMISSION_CHECKLIST.md             # Submission guide
```

### 🚀 Quick Start

#### 1. Run the Analysis Notebook
```bash
cd submission
jupyter notebook aadhaar_pulse_analysis.ipynb
```

#### 2. Launch the Dashboard
```bash
cd dashboard
pip install -r requirements.txt
streamlit run dashboard_app.py
```

#### 3. Generate PDF Report
- Open `submission/AadhaarPulse_Official_Report.md` in VS Code
- Export to PDF: `Ctrl+Shift+P` → "Markdown PDF: Export (pdf)"

### 📊 Key Features

1. **Advanced Analytics**
   - Migration Proxy Detection
   - Saturation Forecasting (Log-Linear Regression)
   - Anomaly Detection (Isolation Forest)
   - Strategic Segmentation (K-Means Clustering)

2. **Interactive Dashboard**
   - Light/Dark Mode Toggle
   - 5 Analysis Views
   - Professional Visualizations
   - UIDAI Branding

3. **Complete Documentation**
   - PDF Report with embedded visualizations
   - Executive summary
   - Code implementation details

### 🎯 Submission Files

**Primary Submission**: `submission/AadhaarPulse_Official_Report.pdf` (to be generated)

**Supporting Files**:
- Jupyter Notebook (`.ipynb`)
- Executive Summary (`walkthrough.md`)
- README and requirements

### 📈 Technologies

- Python 3.10
- pandas, numpy
- scikit-learn (IsolationForest, KMeans, LinearRegression)
- matplotlib, seaborn, plotly
- Streamlit (dashboard)

### 📧 Contact

Team: [Your Team Name]
Email: [Your Email]
Hackathon: UIDAI Data Hackathon 2026

---

**Note**: Actual datasets are located in `E:\aadhar\` parent directory. The notebook automatically detects this path.
