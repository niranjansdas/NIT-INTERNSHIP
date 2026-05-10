import pandas as pd
import numpy as np
from scipy.optimize import curve_fit

# ======== Cauchy 2-term model for real part ========
def cauchy_2term(wavelength, A, B):
    return A + B / (wavelength**2)

# ======== Polynomial model for imaginary part ========
def poly2(wavelength, a, b, c):
    return a + b * wavelength + c * wavelength**2

# ======== Load Aiswarya's Table 5.1 data ========
wavelengths_ref = np.array([420, 430, 440, 450, 460, 470, 480, 490, 500, 510, 520, 530, 540])
n_ref = np.array([1.654, 1.639, 1.633, 1.627, 1.625, 1.615, 1.613, 1.611, 1.610, 1.609, 1.609, 1.609, 1.605])
k_ref = np.array([0.000022, 0.000024, 0.000027, 0.000027, 0.000030, 0.000030, 0.000030,
                  0.000030, 0.000030, 0.000089, 0.000089, 0.000089, 0.000079])

# ======== Fit real part (n) with Cauchy model ========
popt_n, _ = curve_fit(cauchy_2term, wavelengths_ref, n_ref)
A, B = popt_n
print(f"Fitted Cauchy coefficients for n: A = {A}, B = {B}")

# ======== Fit imaginary part (k) with 2nd order polynomial ========
popt_k, _ = curve_fit(poly2, wavelengths_ref, k_ref)
a_k, b_k, c_k = popt_k
print(f"Fitted polynomial coefficients for k: a = {a_k}, b = {b_k}, c = {c_k}")

# ======== Load your Excel file ========
input_path = r"C:\Users\USER\OneDrive\Desktop\study corner\1ST YEAR\Internship\TASKS\TASK 2\New Microsoft Excel Worksheet.xlsx"
df = pd.read_excel(input_path)

# Extract wavelengths (assumed first column)
wavelengths_input = df.iloc[:, 0].values

# Predict n and k
predicted_n = cauchy_2term(wavelengths_input, A, B)
predicted_k = poly2(wavelengths_input, a_k, b_k, c_k)

# Add predictions to dataframe
df["Predicted Real Refractive Index (n)"] = predicted_n
df["Predicted Imaginary Refractive Index (k)"] = predicted_k

# Save output
output_path = r"C:\Users\USER\OneDrive\Desktop\study corner\1ST YEAR\Internship\TASKS\TASK 2\Predicted_Complex_Refractive_Index_Final.xlsx"
df.to_excel(output_path, index=False)

print(f"\n Full complex refractive index predictions saved to:\n{output_path}")
