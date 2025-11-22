"""
36) Crosstab: creează o matrice de contingență între două categorii; normalizează pe rânduri/coloane.
"""
import pandas as pd

df = pd.DataFrame({
    'Client': ['Alice', 'Bob', 'Alice', 'Dan', 'Bob', 'Elena', 'Alice', 'Dan', 'Elena', 'Bob'],
    'Plata': ['Card', 'Cash', 'Card', 'Card', 'Card', 'Cash', 'Cash', 'Cash', 'Card', 'Cash']
})

# Matrice de contigenta
tabel = pd.crosstab(df['Client'], df['Plata'])

# Normalizare pe randuri (procent din fiecare client)
tabel_randuri = pd.crosstab(df['Client'], df['Plata'], normalize='index')

# Normalizare pe coloane (procent din fiecare metoda de plata)
tabel_coloane = pd.crosstab(df['Client'], df['Plata'], normalize='columns')

# Afisare
print("Tabel brut:")
print(tabel)

print("\nNormalizat pe randuri:")
print(tabel_randuri)

print("\nNormalizat pe coloane:")
print(tabel_coloane)
