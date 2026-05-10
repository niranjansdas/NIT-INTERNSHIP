import pandas as pd
import numpy as np
from scipy.optimize import curve_fit

# 2-term and 3-term Cauchy models
def cauchy_2term(wavelength, A, B):
    return A + B / (wavelength**2)

def cauchy_3term(wavelength, A, B, C):
    return A + B / (wavelength**2) + C / (wavelength**4)

# Fit Cauchy equation
def fit_cauchy(wavelengths, refractive_indices, terms=2):
    if terms == 2:
        if len(wavelengths) < 2:
            raise ValueError("At least 2 data points required for 2-term fit.")
        popt, _ = curve_fit(cauchy_2term, wavelengths, refractive_indices)
        return popt
    elif terms == 3:
        if len(wavelengths) < 3:
            raise ValueError("At least 3 data points required for 3-term fit.")
        popt, _ = curve_fit(cauchy_3term, wavelengths, refractive_indices)
        return popt
    else:
        raise ValueError("Only 2 or 3-term fits supported.")

# Predict values using the fitted model
def predict_refractive_indices(wavelengths, coeffs, terms=2):
    if terms == 2:
        return cauchy_2term(np.array(wavelengths), *coeffs)
    else:
        return cauchy_3term(np.array(wavelengths), *coeffs)

# === MAIN ===
if __name__ == "__main__":
    # Step 1: Fit the model using known data
    known_wavelengths = np.array([400, 600])  # You can update this
    known_refractive_indices = np.array([1.601, 1.585])  # You can update this
    terms_to_use = 2  # Change to 3 if you have 3+ data points for fitting

    # Fit the equation
    coeffs = fit_cauchy(known_wavelengths, known_refractive_indices, terms=terms_to_use)
    print(f"Fitted {terms_to_use}-term Cauchy Coefficients: {coeffs}")

    # Step 2: Read Excel with wavelengths
    input_path = r"C:\Users\USER\OneDrive\Desktop\study corner\1ST YEAR\Internship\TASKS\TASK 2\New Microsoft Excel Worksheet.xlsx"
    df = pd.read_excel(input_path)

    # Step 3: Extract wavelengths and predict refractive indices
    input_wavelengths = df.iloc[:, 0].values  # First column
    predicted_n = predict_refractive_indices(input_wavelengths, coeffs, terms=terms_to_use)
    df["Predicted Refractive Index"] = predicted_n

    # Step 4: Save output to new Excel
    output_path = r"C:\Users\USER\OneDrive\Desktop\study corner\1ST YEAR\Internship\New folder\Predicted_Refractive_Index.xlsx"
    df.to_excel(output_path, index=False)

    print(f"\n Predictions saved to:\n{output_path}")
