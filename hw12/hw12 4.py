import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

df = pd.read_csv("dataplt.csv")

temps = df["Temp (deg-C)"].to_numpy()
densities = df["Density (kg/m3)"].to_numpy()

temp_grid = np.arange(int(min(temps)),int(max(temps))+1)

notaknot=CubicSpline(temps,densities,bc_type='not-a-knot')
natural=CubicSpline(temps,densities,bc_type='natural')
clamped=CubicSpline(temps,densities,bc_type=((1,0.0),(1,0.0)))

r_notaknot=notaknot(temp_grid)
r_natural=natural(temp_grid)
r_clamped=clamped(temp_grid)

plt.figure(figsize=(10,6))
plt.plot(temp_grid,r_notaknot,label='NotAKnot')
plt.plot(temp_grid,r_natural,label='Natural')
plt.plot(temp_grid,r_clamped,label='Clamped')

plt.legend()
plt.grid()
plt.show()