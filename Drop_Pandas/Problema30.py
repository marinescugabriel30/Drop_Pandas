"""
30) Rank: calculează rank pe o coloană (ascending/descending, method='dense'); gestionează tie-uri.
"""
import pandas as pd

# Creeaza un DataFrame de exemplu
df = pd.DataFrame({
    'Elev': ['Ana', 'Bogdan', 'Carmen', 'Dan', 'Elena'],
    'Scor': [90, 85, 90, 70, 85]
})

# Rank crescator (scor mic = rank mic)
df['Rank_asc'] = df['Scor'].rank(method='dense', ascending=True)

# Rank descrescator (scor mare = rank mic)
df['Rank_desc'] = df['Scor'].rank(method='dense', ascending=False)

# Afiseaza rezultatul
print(df)
