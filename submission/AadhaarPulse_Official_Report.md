# AadhaarPulse — Integrity & Inclusion Intelligence
## UIDAI Data Hackathon 2026 Official Submission

---

## 1. Problem Statement and Approach

### Problem Statement
India's Aadhaar ecosystem has transitioned from **growth phase** (expanding coverage) to **maintenance phase** (updating existing records). UIDAI requires a decision-support framework to:
1. **Detect Fraud** (Anomalous update patterns).
2. **Identify Societal Shifts** (Internal migration via address changes).
3. **Forecast Saturation** (Predict when districts reach 100% coverage).
4. **Optimize Resources** (Prioritize enrolment kits vs. update centers).

### Analytical Approach
We developed **AadhaarPulse**, a multi-layered analytics framework combining:
- **Descriptive Analytics**: Temporal and spatial trends.
- **Derived Metrics**: Update Intensity Ratio, Biometric Share, Migration Proxy.
- **Predictive Models**: Log-Linear Saturation Forecasting.
- **Unsupervised ML**: K-Means Clustering for Strategic Segmentation.
- **Supervised ML**: Isolation Forest for Anomaly Detection.

---

## 2. Datasets Used

### Primary Data Source
**UIDAI Aggregated Datasets** (provided for hackathon):
1. **Aadhaar Enrolment Dataset**
   - Columns: `date`, `state`, `district`, `pincode`, `age_0_5`, `age_5_17`, `age_18_greater`
   - **Total Records**: 1,006,029
   
2. **Demographic Update Dataset**
   - Columns: `date`, `state`, `district`, `pincode`, `demo_age_5_17`, `demo_age_17_`
   - **Total Records**: 2,071,700
   
3. **Biometric Update Dataset**
   - Columns: `date`, `state`, `district`, `pincode`, `bio_age_5_17`, `bio_age_17_`
   - **Total Records**: 1,861,108

### Aggregation Level
Data was consolidated to **District-Month** granularity (99,619 analytical records) to reduce pincode-level noise while preserving regional patterns.

---

## 3. Methodology

### 3.1 Data Cleaning & Preprocessing
1. **Schema Normalization**: Standardized column names to lowercase.
2. **Date Parsing**: Converted date strings to datetime objects (`format='%d-%m-%Y'`).
3. **Aggregation**: Summed age-group specific counts into `Total_Count` for high-level analysis.
4. **Missing Value Handling**: Filled NaNs with `0` (interpreted as zero activity).
5. **Data Integration**: Used **Full Outer Join** on `['date', 'state', 'district']` to preserve all districts (even those with zero enrolments but active updates).

### 3.2 Feature Engineering
Created 5 derived metrics to enable policy interpretation:
1. **`Update_Ratio`** = `(Demo_Count + Bio_Count) / (Enrol_Count + 1)`  
   *Interpretation*: Ratio > 20 indicates mature maintenance economy.
   
2. **`Bio_Share`** = `Bio_Count / (Total_Updates + 1)`  
   *Interpretation*: High share (>80%) suggests hardware dependency.
   
3. **`Enrol_Roll_3M`**: 3-month rolling average of enrolments per district.  
   *Interpretation*: Smooths seasonal spikes.
   
4. **`Migration_Score`** = `Demo_Count / (Bio_Count + 1)`  
   *Interpretation*: High demographic (address) updates relative to biometric (aging) updates proxy for labor migration.
   
5. **`Decay_Rate`**: Log-linear regression slope of `log1p(Enrol_Count)` over time.  
   *Interpretation*: Negative slope indicates approach to saturation.

### 3.3 Analytical Modules

#### A. Temporal & Spatial Analysis
- Visualized national-level trends (Enrolments vs. Updates).
- Identified top districts by `Update_Ratio` (potential hotspots).

#### B. Societal Trends (Migration Proxy)
- **Method**: Filtered high-volume districts (`Enrol_Count > mean`), calculated `Migration_Score`.
- **Output**: Top 10 migration hubs (e.g., Rudraprayag, Chamoli).

#### C. Saturation Forecasting
- **Method**: For each district, fit `LinearRegression()` on time vs. `log1p(Enrol_Count)`.
- **Output**: Districts with steepest negative decay (e.g., Kanchipuram: -0.15).

#### D. Anomaly Detection
- **Method**: `IsolationForest` with 1% contamination on normalized `[Enrol_Count, Update_Ratio, Bio_Share]`.
- **Output**: 989 anomalous district-months flagged for audit.

#### E. Strategic Segmentation (K-Means)
- **Method**: K-Means (k=4) on same normalized features.
- **Output**: 4 District Archetypes:
  - **Cluster 0**: Steady/Passive (Standard Rural)
  - **Cluster 1**: Expansion Zones (Prioritize Enrolment Kits)
  - **Cluster 2**: Urban Maintenance (Prioritize Update Centers)
  - **Cluster 3**: Special Scrutiny (Audit Required)

---

## 4. Data Analysis and Visualizations

### Key Findings

#### 4.1 Structural Ecosystem
- **Dominance of Updates**: 22 updates for every 1 new enrolment.
- **Implication**: Policy must shift from "Coverage" to "Data Quality & Currency".

#### 4.2 Risk & Fraud Indicators
**Top 5 High-Risk Districts** (Frequent Anomalies):
1. Murshidabad (6 anomalous months)
2. Unnao (5 months)
3. Aurangabad (5 months)
4. Tikamgarh (5 months)
5. Agra (5 months)

*Recommendation*: Deploy mobile audit teams.

#### 4.3 Migration Hubs
**Top Migration Hotspots** (High Address Change Activity):
- Rudraprayag (Uttarakhand movement)
- Chhatrapati Sambhajinagar (Urban expansion)
- Chamoli, Koch Bihar, Paschim Bardhaman

*Insight*: These districts show update patterns consistent with labor migration, distinct from organic growth.

#### 4.4 Saturation Forecast
**Fastest Saturating Districts**:
- Kanchipuram (Decay: -0.15)
- Tiruvarur (Decay: -0.14)
- Nicobars, Tuticorin, Bengaluru Rural

*Implication*: Transition resources from enrolment camps to update centers.

#### 4.5 Growth Opportunities
**Top 5 Districts for New Enrolments**:
- Bengaluru Urban, Pashchim Champaran, Dinajpur Uttar, Purbi Champaran, Banas Kantha

*Recommendation*: Deploy mobile enrolment kits.

#### 4.6 Infrastructure Concerns
Districts with <10% Biometric Share identified for hardware audit.

### Visualizations Generated
1. **Migration Proxy Bar Chart**: Top 10 districts by `Migration_Score`.
2. **Saturation Distribution**: Histogram of `Decay_Rate` across all districts.
3. **Anomaly Scatter Plot**: `Update_Ratio` vs. `Bio_Share` with anomalies highlighted in red.
4. **Strategic Segmentation**: Cluster visualization (`Update_Ratio` vs. `Enrol_Count`).

#### Visualization 1: Migration Proxy Analysis
![Migration Proxy](viz_migration_proxy.png)

**Interpretation**: Districts with high Migration Scores (e.g., Rudraprayag, Chhatrapati Sambhajinagar) show disproportionate demographic (address) updates relative to biometric (aging) updates, indicating potential internal migration patterns.

#### Visualization 2: Saturation Distribution
![Saturation Distribution](viz_saturation_distribution.png)

**Interpretation**: Most districts cluster near zero decay (stable enrolment), while negative outliers (e.g., Kanchipuram: -0.15) indicate rapid approach to full coverage saturation.

#### Visualization 3: Anomaly Detection
![Anomaly Detection](viz_anomaly_detection.png)

**Interpretation**: Red points represent 989 anomalous district-months detected by Isolation Forest. These outliers warrant audit investigation for potential fraud or operational issues.

#### Visualization 4: Strategic Segmentation
![Strategic Segmentation](viz_strategic_segmentation.png)

**Interpretation**: Four distinct policy zones identified:
- **Purple (Cluster 0)**: Standard districts with balanced operations
- **Yellow (Cluster 1)**: Emerging growth zones
- **Teal (Cluster 2)**: Extreme saturation (pure maintenance)
- **Green (Cluster 3)**: Special cases requiring investigation

---

## 5. Code Implementation

### 5.1 Environment Setup
```python
import pandas as pd
import numpy as np
import glob, os
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.cluster import KMeans
```

### 5.2 Data Loading
```python
def load_dataset_type(root_path, folder_keyword, value_cols):
    search_pattern = os.path.join(root_path, f"*{folder_keyword}*", "*.csv")
    files = glob.glob(search_pattern, recursive=True)
    df_list = [pd.read_csv(f) for f in files]
    final_df = pd.concat(df_list, ignore_index=True)
    final_df['date'] = pd.to_datetime(final_df['date'], format='%d-%m-%Y')
    final_df['Total_Count'] = final_df[value_cols].sum(axis=1)
    return final_df
```

### 5.3 Feature Engineering
```python
df_main['Update_Ratio'] = (df_main['Demo_Count'] + df_main['Bio_Count']) / (df_main['Enrol_Count'] + 1)
df_main['Bio_Share'] = df_main['Bio_Count'] / (df_main['Total_Updates'] + 1)
df_main['Enrol_Roll_3M'] = df_main.groupby('district')['Enrol_Count'].transform(
    lambda x: x.rolling(3, min_periods=1).mean()
)
```

### 5.4 Migration Proxy
```python
active_districts['Migration_Score'] = active_districts['Demo_Count'] / (active_districts['Bio_Count'] + 1)
top_migration_hubs = active_districts.sort_values('Migration_Score', ascending=False).head(10)
```

### 5.5 Saturation Forecasting
```python
def calculate_saturation_trend(group):
    X = np.arange(len(group)).reshape(-1, 1)
    y = np.log1p(group['Enrol_Count'].values)
    model = LinearRegression().fit(X, y)
    return model.coef_[0]

decay_slopes = df_main.groupby('district').apply(calculate_saturation_trend)
```

### 5.6 Anomaly Detection
```python
features = ['Enrol_Count', 'Update_Ratio', 'Bio_Share']
X_scaled = StandardScaler().fit_transform(df_main[features].fillna(0))
iso_forest = IsolationForest(contamination=0.01, random_state=42)
df_main['Anomaly_Score'] = iso_forest.fit_predict(X_scaled)
anomalies = df_main[df_main['Anomaly_Score'] == -1]
```

### 5.7 Strategic Segmentation
```python
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
df_main['Cluster'] = kmeans.fit_predict(X_scaled)
cluster_profile = df_main.groupby('Cluster')[features].mean()
```

**Complete code is available in**: `aadhaar_pulse_analysis.ipynb` (included in this submission).

---

## 6. Impact & Policy Recommendations

### Immediate Actions
1. **Deploy Audit Teams** to Murshidabad, Unnao, Aurangabad.
2. **Expand Update Centers** in migration hubs (Rudraprayag, Chamoli).
3. **Hardware Checks** for districts with low biometric share.
4. **Shift Enrolment Kits** from saturating districts (Kanchipuram) to growth zones (Bengaluru Urban).

### Long-Term Strategy
- Use **Strategic Segmentation** to allocate resources:
  - **Cluster 1 (Expansion)**: Mobile enrolment drives.
  - **Cluster 2 (Maintenance)**: Permanent update centers.
  - **Cluster 3 (Risk)**: Continuous monitoring.

---

## 7. Reproducibility

All code, data paths, and visualizations are contained in:
- **Notebook**: `aadhaar_pulse_analysis.ipynb`
- **Executive Summary**: `walkthrough.md`
- **Project Documentation**: `README.md`
- **Dependencies**: `requirements.txt`

The notebook is **Google Colab-ready** and includes fallback synthetic data generation for demonstration purposes.

---

## 8. Conclusion

**AadhaarPulse** transforms raw Aadhaar data into actionable intelligence by:
1. **Detecting fraud** (Isolation Forest).
2. **Identifying migration** (Derived Migration Proxy).
3. **Forecasting saturation** (Log-Linear Regression).
4. **Segmenting districts** (K-Means Clustering).

This solution directly addresses UIDAI's need to transition from "coverage expansion" to "data quality maintenance" and aligns with the hackathon theme: **"Unlocking Societal Trends from Aadhaar Data"**.

---

**Team**: [Your Name/Team Name]  
**Submission Date**: January 18, 2026  
**GitHub**: [To be provided if shortlisted]  
**Contact**: [Your Email]

---

## 9. Interactive Dashboard

**🚀 Live Dashboard**: **[AadhaarPulse Analytics Dashboard](https://streamlit.app)** *(Local deployment ready - Streamlit Cloud link to be added after submission)*

### Dashboard Features:
- **Executive Summary**: Key metrics and top findings at a glance
- **Migration Analysis**: Interactive charts showing migration hotspots with state-wise breakdown
- **Saturation Forecast**: Distribution of 700+ districts with critical cases highlighted
- **Anomaly Detection**: Interactive scatter plot of 989 anomalous patterns
- **Strategic Segmentation**: K-Means cluster visualization with actionable policy interpretations

### Local Deployment Instructions:
```bash
cd E:\aadhar\files
pip install -r requirements.txt
streamlit run dashboard_app.py
```

The dashboard provides **interactive exploration** of all findings and is presentation-ready for UIDAI stakeholder meetings.

**Technologies**: Streamlit, Plotly, pandas, scikit-learn
