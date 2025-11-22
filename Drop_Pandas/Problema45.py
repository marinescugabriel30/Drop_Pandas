"""
45) To Excel multi-sheet: scrie mai multe DataFrame-uri în foi diferite; controlează dtypes.
"""
import pandas as pd

# Creeaza doua DataFrame-uri
df_clienti = pd.DataFrame({
    'ID': [101, 102, 103],
    'Nume': ['Ana', 'Bogdan', 'Carmen'],
    'Activ': [True, False, True]
})

df_comenzi = pd.DataFrame({
    'ID': [101, 102, 104],
    'Produs': ['Laptop', 'Telefon', 'Tableta'],
    'Pret': [3500.0, 2800.5, 1500.0]
})

# Control dtypes explicit
df_clienti = df_clienti.astype({'ID': 'int64', 'Nume': 'string', 'Activ': 'bool'})
df_comenzi = df_comenzi.astype({'ID': 'int64', 'Produs': 'string', 'Pret': 'float64'})

# Scrie in Excel cu foi separate
with pd.ExcelWriter('raport_final.xlsx', engine='xlsxwriter') as writer:
    df_clienti.to_excel(writer, sheet_name='Clienti', index=False)
    df_comenzi.to_excel(writer, sheet_name='Comenzi', index=False)
