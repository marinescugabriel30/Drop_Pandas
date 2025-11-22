"""
42) GroupBy transform: calculează scor normalizat per grup (x-mean_group)/std_group prin .transform.
"""
import pandas as pd

df = pd.DataFrame({
    'Clasa': ['A', 'A', 'A', 'B', 'B', 'B'],
    'Scor': [80, 90, 100, 70, 85, 95]
})

# Calculeaza media si std per grup
media = df.groupby('Clasa')['Scor'].transform('mean')
std = df.groupby('Clasa')['Scor'].transform('std')

# Scor normalizat per grup
df['Scor_normalizat'] = (df['Scor'] - media) / std

# Afiseaza rezultatul
print(df)
