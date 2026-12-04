import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv(r"dataplt.csv")
temperatures = df["Temp (deg-C)"].tolist()
densities = df["Density (kg/m3)"].tolist()

def interpolation(temp, temp_data, density_data):
    
    for i in range(len(temp_data) - 1):
        t1=temp_data[i]
        t2=temp_data[i+1]
        
        if t1<=temp<=t2:
            r1 = density_data[i]
            r2 = density_data[i+1]
            
            r=r1+(r2-r1)*(temp-t1)/(t2-t1)
            return r
        
tempgrid=[]
densitygrid=[]

t=int(min(temperatures))
while t<=int(max(temperatures)):
    d=interpolation(t,temperatures,densities)
    
    tempgrid.append(t)
    densitygrid.append(d)
    t+=1
    

plt.figure(figsize=(8,5))
plt.plot(tempgrid,densitygrid)
plt.grid()
plt.show()