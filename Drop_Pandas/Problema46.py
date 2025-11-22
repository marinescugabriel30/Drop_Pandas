"""
46) Nullable dtypes: convertește la dtype nullable (Int64, boolean, string); explică diferența față de tipurile clasice.
"""
import pandas as pd

# Creeaza un DataFrame cu valori lipsa
df = pd.DataFrame({
    'ID': [101, 102, None, 104],
    'Activ': [True, False, None, True],
    'Nume': ['Ana', 'Bogdan', None, 'Carmen']
})

# Conversie la tipuri nullable
df = df.astype({
    'ID': 'Int64',         # nullable integer
    'Activ': 'boolean',    # nullable boolean
    'Nume': 'string'       # nullable string
})

# Afiseaza tipurile si continutul
print("Tipuri de date:")
print(df.dtypes)

print("\nContinut:")
print(df)
