# -*- coding: utf-8 -*-
"""
Created on Sun Aug 18 15:24:02 2024

@author: Work
"""

import pandas as pd
import numpy as np

# Read the Excel file
file_path = r"C:\Users\USER\OneDrive\Desktop\study corner\1ST YEAR\Internship\New folder\data.xlsx"# Replace with your file path
sheet_name = 'EXTRAPOLATE'  # Replace with your existing sheet name

# Load the Excel sheet into a DataFrame
df = pd.read_excel(file_path, sheet_name=sheet_name, header=None)

# Print the shape of the DataFrame
print("DataFrame shape:", df.shape)

# Extract the wavelengths from the first row, starting from the fourth column
wavelengths = df.iloc[0, 3:].values
print("Wavelengths shape:", wavelengths.shape)

# Extract the alpha_lambda0 values from the first column (excluding the header)
alpha_lambda0_values = df.iloc[1:, 0].values
print("Alpha_lambda0 values shape:", alpha_lambda0_values.shape)

# Extract the Angstrom exponents from the second column (excluding the header)
angstrom_exponents = df.iloc[1:, 1].values
print("Angstrom exponents shape:", angstrom_exponents.shape)

# Create a new DataFrame to store the extrapolated alpha values
extrapolated_df = pd.DataFrame(index=df.index[:len(alpha_lambda0_values)+1], columns=df.columns)

# Set the first row (wavelengths) in the new DataFrame
extrapolated_df.iloc[0, 3:] = wavelengths

# Set the first column (alpha_lambda0 values) in the new DataFrame
extrapolated_df.iloc[1:, 0] = alpha_lambda0_values

# Set the second column (Angstrom exponents) in the new DataFrame
extrapolated_df.iloc[1:, 1] = angstrom_exponents

# Calculate the absorption coefficients for each wavelength
for i in range(1, len(alpha_lambda0_values) + 1):
    alpha_lambda0 = alpha_lambda0_values[i-1]
    beta = angstrom_exponents[i-1]
    for j in range(3, len(wavelengths) + 3):
        lambda_new = wavelengths[j-3]
        # Reference wavelength (lambda0) is assumed to be the first wavelength
        lambda0 = wavelengths[0]
        alpha_lambda_new = alpha_lambda0 * 10**(-3)*(lambda_new / lambda0) ** (-beta)    # unit is Mm-1
        extrapolated_df.iloc[i, j] = alpha_lambda_new

# Save the extrapolated values to a new sheet in the Excel file
new_sheet_name = 'Extrapolated_Results'  # Name of the new sheet
with pd.ExcelWriter(file_path, engine='openpyxl', mode='a') as writer:
    extrapolated_df.to_excel(writer, sheet_name=new_sheet_name, header=False, index=False)

print("Absorption coefficients extrapolated and saved successfully to a new sheet.")
