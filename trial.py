# -- coding: utf-8 --
"""
Created on Sun Aug 18 15:24:02 2024
@author: Work
"""

import pandas as pd
import numpy as np
import os

# Input and output file paths
input_file_path = r"C:\Users\USER\OneDrive\Desktop\study corner\1ST YEAR\Internship\New folder\data.xlsx"
output_file_path = routput_file_path = r"C:\Users\USER\OneDrive\Desktop\study corner\1ST YEAR\Internship\New folder\extrapolated_results.xlsx"
  # Save to root C:\ to avoid Desktop/OneDrive issues

# Sheet name to read from
sheet_name = 'EXTRAPOLATE'

# Step 1: Load the Excel file
try:
    df = pd.read_excel(input_file_path, sheet_name=sheet_name, header=None)
    print(f" Loaded data from: {input_file_path}")
except Exception as e:
    print(f" Failed to load Excel file: {e}")
    exit()

# Step 2: Extract data
print(" DataFrame shape:", df.shape)

wavelengths = df.iloc[0, 3:].values
alpha_lambda0_values = df.iloc[1:, 0].values
angstrom_exponents = df.iloc[1:, 1].values

print(" Wavelengths shape:", wavelengths.shape)
print(" Alpha_lambda0 values shape:", alpha_lambda0_values.shape)
print(" Angstrom exponents shape:", angstrom_exponents.shape)

# Step 3: Prepare output DataFrame
extrapolated_df = pd.DataFrame(index=df.index[:len(alpha_lambda0_values)+1], columns=df.columns)
extrapolated_df.iloc[0, 3:] = wavelengths
extrapolated_df.iloc[1:, 0] = alpha_lambda0_values
extrapolated_df.iloc[1:, 1] = angstrom_exponents

# Step 4: Perform extrapolation
lambda0 = wavelengths[0]
for i in range(1, len(alpha_lambda0_values) + 1):
    alpha_lambda0 = alpha_lambda0_values[i - 1]
    beta = angstrom_exponents[i - 1]
    for j in range(3, len(wavelengths) + 3):
        lambda_new = wavelengths[j - 3]
        alpha_lambda_new = alpha_lambda0 * 10**(-3) * (lambda_new / lambda0) ** (-beta)  # Mm^-1
        extrapolated_df.iloc[i, j] = alpha_lambda_new

# Step 5: Round values for readability
extrapolated_df = extrapolated_df.round(6)

# Step 6: Save to Excel
print(f" Saving extrapolated data to: {output_file_path}")
try:
    with pd.ExcelWriter(output_file_path, engine='openpyxl') as writer:
        extrapolated_df.to_excel(writer, sheet_name='Extrapolated_Results', header=False, index=False)
    print(" File saved successfully!")
except Exception as e:
    print(f" Failed to save Excel file: {e}")
    exit()

# Step 7: Confirm success
if os.path.exists(output_file_path):
    print(f" File successfully created: {output_file_path}")
else:
    print(" Something went wrong — file not found after saving.")