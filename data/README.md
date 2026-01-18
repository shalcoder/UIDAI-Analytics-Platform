# Dataset Directory

## Overview
This folder is designated for the UIDAI Aadhaar datasets used in the analysis.

## Expected Data Structure
The actual datasets are located in the parent directory: `E:\aadhar\`

### Datasets:
1. **Enrolment Data**: `E:\aadhar\api_data_aadhar_enrolment\`
   - Schema: `date, state, district, pincode, age_0_5, age_5_17, age_18_greater`
   
2. **Demographic Updates**: `E:\aadhar\api_data_aadhar_demographic\`
   - Schema: `date, state, district, pincode, demo_age_5_17, demo_age_17_`
   
3. **Biometric Updates**: `E:\aadhar\api_data_aadhar_biometric\`
   - Schema: `date, state, district, pincode, bio_age_5_17, bio_age_17_`

## Note
The notebook automatically detects data from `E:/aadhar` or falls back to synthetic data generation if no files are found, ensuring the solution runs in any environment.
