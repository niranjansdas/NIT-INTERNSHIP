import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.dates as mdates

# Load Excel and skip first 8 rows
file_path = r"C:\Users\USER\OneDrive\Desktop\study corner\1ST YEAR\Internship\New folder\data.xlsx"
df = pd.read_excel(file_path, skiprows=8)

# Use the second column as time (column index 1)
time_strings = df.iloc[:, 1]
formatted_times = pd.to_datetime(time_strings.astype(str), format='%H:%M:%S')

# Filter numeric column headers (likely size bins like 0.1, 0.2, ..., 1.0 etc.)
wavelengths = []
columns_to_use = []

for col in df.columns[2:]:  # skip first two columns (date and time)
    try:
        wl = float(col)
        wavelengths.append(wl)
        columns_to_use.append(col)
    except (ValueError, TypeError):
        continue  # skip non-numeric columns

# Extract extinction coefficients
extinction_coefficients = df[columns_to_use].astype(float).values.T  # Transposed for pcolormesh

# Plot
plt.figure(figsize=(10, 6))
plt.pcolormesh(formatted_times, wavelengths, extinction_coefficients, shading='auto', cmap='jet')
plt.colorbar(label='Particle Concentration (counts/Litre)')
plt.xlabel('Time (HH:MM)')
plt.ylabel('Size (nm)')

# Format x-axis ticks
plt.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=2))
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))

plt.title("Particle Size Distribution Over Time")
plt.tight_layout()
plt.show()
