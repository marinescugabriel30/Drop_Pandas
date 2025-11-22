"""
38) Join pe index: setează index pe cheie; fă join între două DataFrame-uri pe index.
"""
import pandas as pd

# DataFrame 1: informatii despre clienti
df_clienti = pd.DataFrame({
    'ID': [101, 102, 103],
    'Nume': ['Ana', 'Bogdan', 'Carmen']
}).set_index('ID')

# DataFrame 2: comenzi plasate
df_comenzi = pd.DataFrame({
    'ID': [101, 102, 104],
    'Comanda': ['Laptop', 'Telefon', 'Tableta']
}).set_index('ID')

# Join pe index (ID)
df_join = df_clienti.join(df_comenzi, how='left')

# Afisare rezultat
print("Join pe index:")
print(df_join)
