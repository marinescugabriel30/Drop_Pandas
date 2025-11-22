"""
10) GroupBy custom: agregat custom (coef. variație = std/mean) cu tratament pentru mean=0.
"""
import pandas as pd
import numpy as np

df = pd.DataFrame({
    'Grup': ['A', 'A', 'B', 'B', 'B', 'C'],
    'Valoare': [10, 15, 0, 0, 0, 20]
})

# Functie custom pentru coeficientul de variatie
def coef_variatie(x):
    medie = x.mean()
    std = x.std()
    if medie == 0:
        return np.nan  
    return std / medie

# Grupare si aplicare agregare custom
rezultat = df.groupby('Grup')['Valoare'].agg(coef_variatie).reset_index()

print(rezultat)

