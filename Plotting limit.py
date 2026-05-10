import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.dates as mdates

# File path and sheet
file_path = r"C:\Users\USER\OneDrive\Desktop\study corner\1ST YEAR\Internship\New folder\data.xlsx"
sheet_name = 'Sheet2a'

# Read sheet without headers
df = pd.read_excel(file_path, sheet_name=sheet_name, header=None)

# Extract time from first row (skip the first cell)
time_strings = df.iloc[0, 1:].astype(str)
formatted_times = pd.to_datetime(time_strings, format='%H:%M:%S')

# Extract wavelengths from first column (skip the first cell)
wavelengths = df.iloc[1:, 0].astype(float).values

# Extract extinction coefficient values (data grid)
extinction_coefficients = df.iloc[1:, 1:].astype(float).values

# Create the plot
plt.figure(figsize=(10, 6))
mesh = plt.pcolormesh(
    formatted_times,
    wavelengths,
    extinction_coefficients,
    shading='auto',
    cmap='jet',
    vmin=0,
    vmax=1500   # Updated limit
)

plt.colorbar(mesh, label='Particle Concentration (counts/Litre)')
plt.xlabel('Time (HH:MM)')
plt.ylabel('Size (nm)')
plt.title('Time vs Particle Size Distribution')

# Format x-axis
plt.gca().xaxis.set_major_locator(mdates.MinuteLocator(interval=2))
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
