import numpy as np

# Wavelengths in nm
wavelengths = np.array([350, 550, 700])

# Example measurements (replace these with your actual data!)
# Each array should contain 3 values corresponding to 350, 550, 700 nm
C_ext = np.array([2.1, 1.7, 1.3])  # example extinction cross-section
C_abs = np.array([1.0, 0.85, 0.7])  # example absorption cross-section

# Compute SSA if not directly available
SSA = 1 - (C_abs / C_ext)

# Function to calculate Angstrom Exponent between two wavelengths
def angstrom_exponent(property_values, lambda1, lambda2):
    P1 = property_values[wavelengths == lambda1][0]
    P2 = property_values[wavelengths == lambda2][0]
    return - (np.log(P1) - np.log(P2)) / (np.log(lambda1) - np.log(lambda2))

# Calculate EAE, AAE, SSAAE for both wavelength pairs
results = {}

for (l1, l2) in [(350, 550), (550, 700)]:
    label = f"({l1}-{l2}nm)"
    results[f"EAE {label}"] = angstrom_exponent(C_ext, l1, l2)
    results[f"AAE {label}"] = angstrom_exponent(C_abs, l1, l2)
    results[f"SSAAE {label}"] = angstrom_exponent(SSA, l1, l2)

# Output the results

for key, value in results.items():
    print(f"{key}: {value:.3f}")
