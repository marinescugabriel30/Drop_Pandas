"""
6) Subset & copy: selectează subset cu .loc/.iloc; explică view vs copy; evită SettingWithCopyWarning.
"""
import pandas as pd

df = pd.DataFrame({
    'Nume': ['Ana', 'Bogdan', 'Carmen', 'Daria'],
    'Varsta': [23, 35, 29, 22],
    'Oras': ['Cluj', 'Bucuresti', 'Cluj', 'Iasi']
})

# Selectie cu .loc (pe etichete)
subset_loc = df.loc[df['Oras'] == 'Cluj', ['Nume', 'Varsta']]

# Selectie cu .iloc (pe pozitii)
subset_iloc = df.iloc[0:2, 0:2]  # primele 2 randuri si primele 2 coloane

# Creeaza o copie explicita pentru a evita SettingWithCopyWarning
copie = subset_loc.copy()

# Modifica in siguranta o valoare
copie.loc[0, 'Varsta'] = 24

print(copie)
