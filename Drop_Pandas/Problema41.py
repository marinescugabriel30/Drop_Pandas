"""
41) Reshape 3D: lucrează cu panel-like (stochează 3 dimensiuni ca MultiIndex); extrage o „felie” 2D.
"""
import pandas as pd
import numpy as np

# Creeaza date pentru 3 entitati, 3 ani, 2 variabile
entitati = ['A', 'B', 'C']
ani = [2021, 2022, 2023]
variabile = ['Vanzari', 'Profit']

# Creeaza MultiIndex 3D
index = pd.MultiIndex.from_product([entitati, ani, variabile], names=['Entitate', 'An', 'Variabila'])

# Creeaza un DataFrame panel-like
df = pd.DataFrame({
    'Valoare': np.random.randint(100, 1000, size=len(index))
}, index=index)

# Reshape: extrage felia 2D pentru entitatea 'B'
felie_B = df.loc['B'].unstack()

# Reshape: extrage felia 2D pentru anul 2022
felie_2022 = df.xs(2022, level='An').unstack()

# Afiseaza rezultatele
print("Felia 2D pentru entitatea B:")
print(felie_B)

print("\nFelia 2D pentru anul 2022:")
print(felie_2022)
