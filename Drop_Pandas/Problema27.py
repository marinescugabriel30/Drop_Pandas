"""
27) Quantile groupby: calculează cuantile per grup; construiește un tabel rezumat.
"""
import pandas as pd
import numpy as np

# Creeaza un DataFrame de exemplu
df = pd.DataFrame({
    'Grup': ['A', 'A', 'A', 'B', 'B', 'B', 'B'],
    'Scor': [10, 15, 20, 30, 35, 40, 100]
})

# Define cuantilele dorite
cuantile = [0.25, 0.5, 0.75]

# Calculeaza cuantilele per grup
rezumat = df.groupby('Grup')['Scor'].quantile(cuantile).unstack()

# Redenumeste coloanele
rezumat.columns = [f'Q{int(q*100)}' for q in cuantile]

# Afiseaza tabelul rezumat
print(rezumat)
