"""
15) Resample: serie zilnică → lunar (sum și mean); forward-fill pentru lipsuri; compară sum vs mean.
"""
import pandas as pd
import numpy as np

date = pd.date_range(start='2025-01-01', end='2025-03-31', freq='D')
np.random.seed(0)
valori = np.random.randint(10, 100, size=len(date)).astype(float)

# Introduce artificial NaN
valori[5:10] = np.nan
valori[50:55] = np.nan

# Creeaza DataFrame
df = pd.DataFrame({'Data': date, 'Vanzari': valori})
df.set_index('Data', inplace=True)

# Forward-fill pentru valori lipsa
df_ffill = df.ffill()

# Resample lunar: suma si media
lunar_sum = df_ffill.resample('ME').sum()
lunar_mean = df_ffill.resample('ME').mean()

# Compara rezultatele
print("Agregare lunara - suma:")
print(lunar_sum)
print("\nAgregare lunara - media:")
print(lunar_mean)
