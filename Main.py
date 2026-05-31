import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import seaborn as sns
df=pd.read_csv("FuelConsumption.csv")
print(df.head())
print(df.columns)
df_grouped = df.groupby('VEHICLECLASS').mean(numeric_only=True)
print(df_grouped)
x = np.arange(0, len(df_grouped.index))
plt.plot()
plt.bar(x, df_grouped['FUELCONSUMPTION_CITY'], bottom=df_grouped['FUELCONSUMPTION_HWY'],
color = '#1D2F6F')
plt.bar(x, df_grouped['FUELCONSUMPTION_HWY'], color = '#8390FA')
plt.bar(x, df_grouped['FUELCONSUMPTION_COMB'], bottom=df_grouped['FUELCONSUMPTION_COMB'],
color = '#6EAF46')
plt.show()