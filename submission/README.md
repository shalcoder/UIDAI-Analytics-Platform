# AadhaarPulse — Integrity & Inclusion Intelligence
**UIDAI Data Hackathon 2026 Submission**

## 1. Project Overview
**AadhaarPulse** is an integrated analytics framework designed to unlock societal trends from Aadhaar Enrolment and Update datasets. It goes beyond simple counting to identify structural shifts in the Indian demographic landscape.

## 2. Key Features
*   **Societal Trends Analysis**:
    *   **Migration Hub Detection**: Uses the ratio of Demographic Updates (address changes) to Biometric Updates to identify districts experiencing high labor migration.
    *   **Saturation Forecasting**: Models enrolment decay to predict when districts transition from "Growth Phase" to "Maintenance Phase".
*   **Anomaly Detection**: Uses `IsolationForest` to strictly identify outlier months indicative of operational issues or potential fraud.
*   **Inclusion Tracking**: Monitors child enrolment and biometric update compliance.

## 3. Repository Structure
*   `aadhaar_pulse_analysis.ipynb`: **Main Submission**. A Google Colab-ready Jupyter Notebook containing the full analysis pipeline.
*   `walkthrough.md`: Executive Summary of insights generated from the provided datasets.

## 4. How to Run
1.  Open `aadhaar_pulse_analysis.ipynb` in Google Colab or Jupyter Lab.
2.  **Zero-Config Data Loading**:
    *   The notebook automatically detects if local data is present in `e:/aadhar`.
    *   If NO data is found, it **automatically generates extensive synthetic data** to demonstrate all features (Migration Analysis, Anomaly Detection) without crashing.
3.  Run All Cells.

## 5. Dependencies
*   `pandas`
*   `numpy`
*   `matplotlib`
*   `seaborn`
*   `scikit-learn`
