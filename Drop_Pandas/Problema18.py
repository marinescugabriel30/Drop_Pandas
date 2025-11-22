"""
18) Categoriale: convertește o coloană frecvent repetată la 'category'; compară memory_usage înainte/după.
"""
import pandas as pd
import numpy as np

# Creeaza un DataFrame cu o coloana repetata
np.random.seed(0)
df = pd.DataFrame({
    'ID': range(10000),
    'Oras': np.random.choice(['Cluj', 'Iasi', 'Bucuresti', 'Timisoara'], size=10000)
})

# Consum de memorie inainte de conversie
mem_before = df.memory_usage(deep=True)

# Conversie la tip categorial
df['Oras'] = df['Oras'].astype('category')

# Consum de memorie dupa conversie
mem_after = df.memory_usage(deep=True)

# Comparatie
print("Memorie inainte (bytes):")
print(mem_before)
print("\nMemorie dupa (bytes):")
print(mem_after)

print(f"\nReducere pe coloana 'Oras': {mem_before['Oras'] - mem_after['Oras']} bytes")
