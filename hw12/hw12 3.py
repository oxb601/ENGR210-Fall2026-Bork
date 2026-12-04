import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d

df=pd.read_csv("dataplt.csv")

temps = df["Temp (deg-C)"].to_numpy()
densities = df["Density (kg/m3)"].to_numpy()

spline = interp1d(temps,densities,kind='quadratic')

temp_grid=np.arange(int(min(temps)),int(max(temps))+1)

density_grid=spline(temp_grid)

plt.figure(figsize=(8,5))
plt.plot(temp_grid,density_grid)
plt.grid()
plt.show()