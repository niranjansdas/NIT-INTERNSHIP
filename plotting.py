import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Define 2-term Cauchy equation
def cauchy_2term(wavelength, A, B):
    return A + B / (wavelength**2)

# Load Excel data (update sheet_name if needed)
excel_path = r"C:\Users\USER\OneDrive\Desktop\study corner\1ST YEAR\Internship\New folder\Predicted_Refractive_Index.xlsx"
df = pd.read_excel(excel_path)

# Extract columns (assumes wavelengths in col 0, refractive indices in col 1)
wavelengths = df.iloc[:, 0].to_numpy()
refractive_indices = df.iloc[:, 1].to_numpy()

# Filter out NaNs
valid_mask = ~np.isnan(wavelengths) & ~np.isnan(refractive_indices)
wavelengths = wavelengths[valid_mask]
refractive_indices = refractive_indices[valid_mask]

# Fit 2-term Cauchy model
popt, _ = curve_fit(cauchy_2term, wavelengths, refractive_indices)
A, B = popt

# Predict over a smooth range for plotting
smooth_wavelengths = np.linspace(min(wavelengths), max(wavelengths), 300)
predicted_indices = cauchy_2term(smooth_wavelengths, A, B)

# Plot
plt.figure(figsize=(8, 5))
plt.plot(wavelengths, refractive_indices, 'o', label='Measured Data', color='blue')
plt.plot(smooth_wavelengths, predicted_indices, '-', label='Cauchy Fit', color='red')
plt.xlabel("Wavelength (nm)")
plt.ylabel("Refractive Index")
plt.title("Refractive Index vs. Wavelength")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
