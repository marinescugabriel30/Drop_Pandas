"""
4) Filtrare compusă: filtrează rânduri după condiții multiple numeric + text (str.contains, case-insensitive)
"""
import pandas as pd
df = pd.DataFrame({
    'Nume': ['Ana', 'Bogdan', 'Carmen', 'Daria'],
    'Vârstă': [23, 35, 29, 22],
    'Oraș': ['Cluj', 'Bucuresti', 'Cluj-Napoca', 'Iasi']
})
# Filtrare compusa:
# - Varsta mai mare de 25
# - Oras contine 'cluj' (case-insensitive)
filtrat = df[
    (df['Vârstă'] > 23) &
    (df['Oraș'].str.contains('cluj', case=False, na=False))
]

# Afiseaza rezultatul
print(filtrat)
