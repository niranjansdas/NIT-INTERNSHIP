import numpy as np

def fit_cauchy_2term(wavelengths, refractive_indices):
    """
    Fits a 2-term Cauchy dispersion equation (n(λ) = A + B/λ^2)
    to the given data points.
    """
    if len(wavelengths) < 2 or len(refractive_indices) < 2:
        print("Error: At least two data points are required for 2-term Cauchy fit.")
        return None

    if len(wavelengths) != len(refractive_indices):
        print("Error: Wavelengths and refractive indices lists must have the same length.")
        return None

    l = np.array(wavelengths)
    n = np.array(refractive_indices)

    X = np.column_stack([np.ones_like(l), 1 / l**2])

    try:
        coefficients, _, _, _ = np.linalg.lstsq(X, n, rcond=None)
        A, B = coefficients
        return A, B
    except np.linalg.LinAlgError as e:
        print(f"Error during fitting: {e}")
        return None

def fit_cauchy_3term(wavelengths, refractive_indices):
    """
    Fits a 3-term Cauchy dispersion equation (n(λ) = A + B/λ^2 + C/λ^4)
    to the given data points.
    """
    if len(wavelengths) < 3 or len(refractive_indices) < 3:
        print("Error: At least three data points are required for 3-term Cauchy fit.")
        return None

    if len(wavelengths) != len(refractive_indices):
        print("Error: Wavelengths and refractive indices lists must have the same length.")
        return None

    l = np.array(wavelengths)
    n = np.array(refractive_indices)

    X = np.column_stack([np.ones_like(l), 1 / l**2, 1 / l**4])

    try:
        coefficients, _, _, _ = np.linalg.lstsq(X, n, rcond=None)
        A, B, C = coefficients
        return A, B, C
    except np.linalg.LinAlgError as e:
        print(f"Error during fitting: {e}")
        return None

def predict_cauchy(coefficients, target_wavelengths):
    """
    Predicts refractive index values using fitted Cauchy coefficients.
    """
    target_l = np.array(target_wavelengths)

    if len(coefficients) == 2:
        A, B = coefficients
        return A + B / target_l**2
    elif len(coefficients) == 3:
        A, B, C = coefficients
        return A + B / target_l**2 + C / target_l**4
    else:
        print("Error: Invalid number of coefficients. Expected 2 or 3.")
        return None

if __name__ == "__main__":
    # --- Example Usage for 2-term Cauchy ---
    print("--- 2-Term Cauchy Equation Example ---")
    psl_wavelengths_2pt = [400, 600]
    psl_refractive_indices_2pt = [1.601, 1.585]  # Hypothetical values

    print(f"Given data points: Wavelengths {psl_wavelengths_2pt} nm, Refractive Indices {psl_refractive_indices_2pt}")

    cauchy_coeffs_2term = fit_cauchy_2term(psl_wavelengths_2pt, psl_refractive_indices_2pt)

    if cauchy_coeffs_2term:
        A_2, B_2 = cauchy_coeffs_2term
        print(f"Fitted 2-term Cauchy coefficients: A = {A_2:.4f}, B = {B_2:.2e}")

        predict_at_wavelengths_2term = [450, 500, 550, 650, 700]  # nm
        predicted_n_2term = predict_cauchy(cauchy_coeffs_2term, predict_at_wavelengths_2term)

        print("\nPredicted Refractive Indices (2-term Cauchy):")
        for wl, n_pred in zip(predict_at_wavelengths_2term, predicted_n_2term):
            print(f"  Wavelength: {wl} nm, Refractive Index: {n_pred:.4f}")

    print("\n" + "="*50 + "\n")

    # --- Example Usage for 3-term Cauchy ---
    print("--- 3-Term Cauchy Equation Example ---")
    psl_wavelengths_3pt = [400, 500, 600]
    psl_refractive_indices_3pt = [1.601, 1.593, 1.585]  # Hypothetical values

    print(f"Given data points: Wavelengths {psl_wavelengths_3pt} nm, Refractive Indices {psl_refractive_indices_3pt}")

    cauchy_coeffs_3term = fit_cauchy_3term(psl_wavelengths_3pt, psl_refractive_indices_3pt)

    if cauchy_coeffs_3term:
        A_3, B_3, C_3 = cauchy_coeffs_3term
        print(f"Fitted 3-term Cauchy coefficients: A = {A_3:.4f}, B = {B_3:.2e}, C = {C_3:.2e}")

        predict_at_wavelengths_3term = [450, 550, 650, 700, 750]  # nm
        predicted_n_3term = predict_cauchy(cauchy_coeffs_3term, predict_at_wavelengths_3term)

        print("\nPredicted Refractive Indices (3-term Cauchy):")
        for wl, n_pred in zip(predict_at_wavelengths_3term, predicted_n_3term):
            print(f"  Wavelength: {wl} nm, Refractive Index: {n_pred:.4f}")

    print("\n" + "="*50 + "\n")

    # --- Example with insufficient data ---
    print("--- Insufficient Data Example ---")
    insufficient_wavelengths = [500]
    insufficient_indices = [1.59]
    print(f"Attempting 2-term fit with insufficient data: {insufficient_wavelengths}, {insufficient_indices}")
    fit_cauchy_2term(insufficient_wavelengths, insufficient_indices)
    print(f"Attempting 3-term fit with insufficient data: {insufficient_wavelengths}, {insufficient_indices}")
    fit_cauchy_3term(insufficient_wavelengths, insufficient_indices)
