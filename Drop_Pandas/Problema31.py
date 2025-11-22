"""
31) Sample: extrage eșantioane aleatoare de rânduri (frac, n) cu seed fix; fără înlocuire.
"""
import pandas as pd

# Creeaza un DataFrame de exemplu
df = pd.DataFrame({
    'ID': range(1, 11),
    'Scor': [88, 92, 75, 90, 85, 78, 95, 80, 70, 89]
})

# Esantion: 30% din randuri, fara inlocuire, seed fix
sample_frac = df.sample(frac=0.3, replace=False, random_state=42)

# Esantion: 4 randuri, fara inlocuire, seed fix
sample_n = df.sample(n=4, replace=False, random_state=42)

# Afiseaza rezultatele
print("Esantion frac=0.3:")
print(sample_frac)

print("\nEsantion n=4:")
print(sample_n)

