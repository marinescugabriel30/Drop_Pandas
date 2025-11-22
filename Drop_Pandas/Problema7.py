"""
7) Imputare lipsuri: NaN numeric → mediană pe coloană; string → '(missing)'.
"""
import pandas as pd
import numpy as np

# Creeaza un DataFrame cu valori lipsa
df = pd.DataFrame({
    'ID': ['001', '002', np.nan, '004'],
    'Nume': ['Ana', np.nan, 'Carmen', 'Daria'],
    'Varsta': [23, np.nan, 29, np.nan]
})

# Imputare numerica: inlocuieste NaN cu mediana pe coloana
for col in df.select_dtypes(include='number').columns:
    mediana = df[col].median()
    df[col].fillna(mediana, inplace=True)

# Imputare text: inlocuieste NaN cu '(missing)'
for col in df.select_dtypes(include='object').columns:
    df[col].fillna('(missing)', inplace=True)

# Afiseaza rezultatul
print(df)
