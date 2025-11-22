"""
19) Export CSV/Parquet: salvează fără index CSV; salvează Parquet (dacă pyarrow/fastparquet); compară dimensiuni.
"""
import pandas as pd
import numpy as np
import os

df = pd.DataFrame({
    'ID': range(10000),
    'Oras': np.random.choice(['Cluj', 'Iasi', 'Bucuresti', 'Timisoara'], size=10000),
    'Vanzari': np.random.randint(100, 1000, size=10000)
})

# Salveaza CSV fara index
df.to_csv('vanzari.csv', index=False)

# Salveaza Parquet (necesita pyarrow sau fastparquet)
df.to_parquet('vanzari.parquet', index=False)

# Compara dimensiunile
csv_size = os.path.getsize('vanzari.csv')
parquet_size = os.path.getsize('vanzari.parquet')

print(f"Dimensiune CSV: {csv_size / 1024:.2f} KB")
print(f"Dimensiune Parquet: {parquet_size / 1024:.2f} KB")
