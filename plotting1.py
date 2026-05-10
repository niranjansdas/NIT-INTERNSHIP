import pandas as pd
import matplotlib.pyplot as plt

# Read your final predicted Excel file:
input_path = r"C:\Users\USER\OneDrive\Desktop\study corner\1ST YEAR\Internship\TASKS\TASK 2\TestingPredicted_Complex_Refractive_Index_Final.xlsx"
df = pd.read_excel(input_path)

# Extract columns
wavelengths = df.iloc[:, 0].values
n_predicted = df["Predicted Real Refractive Index (n)"].values
k_predicted = df["Predicted Imaginary Refractive Index (k)"].values

# Plotting
plt.figure(figsize=(10, 6))
plt.plot(wavelengths, n_predicted, label='Real part (n)', color='blue', linewidth=2)
plt.plot(wavelengths, k_predicted, label='Imaginary part (k)', color='red', linestyle='--', linewidth=2)

plt.title('Refractive Index vs Wavelength')
plt.xlabel('Wavelength (nm)')
plt.ylabel('Refractive Index')
plt.legend()
plt.grid(True)
plt.tight_layout()

# Save the plot as image
output_plot_path = r"C:\Users\USER\OneDrive\Desktop\study corner\1ST YEAR\Internship\TASKS\TASK 2\TestingRefractive_Index_Plot.png"
plt.savefig(output_plot_path, dpi=300)

# Show plot
plt.show()

print(f"\n Plot successfully saved to:\n{output_plot_path}")
