"""
20) Schemă simplă: definește dict col→(dtype, nullable) și validează DataFrame-ul; raportează abateri.
"""
import pandas as pd
import numpy as np

# Creeaza un DataFrame de test
df = pd.DataFrame({
    'ID': ['001', '002', '003', None],
    'Varsta': [25, 'treizeci', 40, 35],
    'Activ': [True, False, None, True]
})

# Schema simpla: coloana → (tip dorit, nullable)
schema = {
    'ID': (str, False),
    'Varsta': (int, False),
    'Activ': (bool, True)
}

# Functie de validare
def valideaza_schema(df, schema):
    abateri = []

    for col, (tip, nullable) in schema.items():
        if col not in df.columns:
            abateri.append(f"Coloana lipsa: {col}")
            continue

        # Verifica valori lipsa
        if not nullable and df[col].isnull().any():
            abateri.append(f"Valori lipsa nepermise in '{col}'")

        # Verifica tipuri
        for i, val in enumerate(df[col]):
            if pd.isnull(val):
                continue
            try:
                tip(val)
            except (ValueError, TypeError):
                abateri.append(f"Tip invalid in '{col}' la index {i}: {val} ({type(val).__name__})")

    return abateri

# Aplica validarea
erori = valideaza_schema(df, schema)

# Raporteaza
if erori:
    print("Abateri detectate:")
    for eroare in erori:
        print("-", eroare)
else:
    print("DataFrame valid conform schemei.")
