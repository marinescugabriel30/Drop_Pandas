"""
13) One-hot encoding: pd.get_dummies pe coloană categorială (inclusiv NaN); concat cu originalul.
"""
import pandas as pd
import numpy as np

# Creeaza un DataFrame cu valori lipsa
df = pd.DataFrame({
    'ID': ['001', '002', '003', '004'],
    'Categorie': ['A', 'B', np.nan, 'A']
})

# One-hot encoding pe coloana 'Categorie', include NaN
dummies = pd.get_dummies(df['Categorie'], prefix='Cat', dummy_na=True)

# Concateneaza cu DataFrame-ul original
df_final = pd.concat([df, dummies], axis=1)

# Afiseaza rezultatul
print(df_final)
