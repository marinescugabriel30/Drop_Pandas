"""
43) Window pe grupuri: aplicații rolling per grup folosind GroupBy.rolling; agregă rezultatul.
"""
import pandas as pd

df = pd.DataFrame({
    'Categorie': ['A', 'A', 'A', 'B', 'B', 'B'],
    'Timp': [1, 2, 3, 1, 2, 3],
    'Valoare': [10, 20, 30, 40, 50, 60]
})

# Sorteaza pentru rolling corect
df = df.sort_values(['Categorie', 'Timp'])

# Aplica rolling pe fiecare grup (fereastra de 2)
rolling_media = (
    df.groupby('Categorie')['Valoare']
    .rolling(window=2)
    .mean()
    .reset_index(level=0, drop=True)
)

# Adauga rezultatul in DataFrame
df['Media_rolling'] = rolling_media

# Afiseaza rezultatul
print(df)
