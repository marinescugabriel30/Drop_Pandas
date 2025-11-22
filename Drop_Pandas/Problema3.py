"""
3) Încărcare CSV: citește un CSV mic cu dtype forțat pentru coloana ID (string); verifică dtypes și NA per coloană
"""
import pandas as pd

# Citeste fisierul CSV si forteaza coloana 'ID' sa fie string
df = pd.read_csv('fisier.csv', dtype={'ID': str})

# Afiseaza tipurile de date pentru fiecare coloana
print("Tipuri de date:")
print(df.dtypes)

# Afiseaza numarul de valori lipsa (NA) pentru fiecare coloana
print("\nValori lipsa pe coloana:")
print(df.isna().sum())
