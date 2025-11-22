"""
35) Value counts normalizat: calculează distribuția relativă a unei coloane categoriale.
"""
import pandas as pd

df = pd.DataFrame({
    'Categorie': ['A', 'B', 'A', 'C', 'B', 'A', 'C', 'C', 'C', 'B']
})

# Distribuție absolută
distributie_absoluta = df['Categorie'].value_counts()

# Distribuție relativă (procentuală)
distributie_relativa = df['Categorie'].value_counts(normalize=True)

# Afiseaza rezultatele
print("Distributie absoluta:")
print(distributie_absoluta)

print("\nDistributie relativa:")
print(distributie_relativa)
