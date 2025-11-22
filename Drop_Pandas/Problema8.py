"""
8) Duplicate: detectează duplicate pe subset de coloane; elimină păstrând primul/ultimul; raportează numărul eliminat.
"""
import pandas as pd

df = pd.DataFrame({
    'ID': ['001', '002', '003', '002', '004', '003'],
    'Nume': ['Ana', 'Bogdan', 'Carmen', 'Bogdan', 'Daria', 'Carmen'],
    'Varsta': [23, 35, 29, 35, 22, 29]
})

# Detecteaza duplicate pe subsetul ['ID', 'Nume']
# keep='first' pastreaza primul rand, 'last' pastreaza ultimul
duplicat_mask = df.duplicated(subset=['ID', 'Nume'], keep='first')

# Numarul de duplicate eliminate
numar_eliminate = duplicat_mask.sum()

# Elimina duplicatele
df_curat = df[~duplicat_mask]

print(f"Randuri eliminate: {numar_eliminate}")
print(df_curat)
