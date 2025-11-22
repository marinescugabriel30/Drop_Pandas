"""
47) Aranjare coloane: mută o coloană la început/sfârșit; redenumește mai multe coloane în serie
"""
import pandas as pd

# Creeaza un DataFrame de exemplu
df = pd.DataFrame({
    'ID': [101, 102, 103],
    'Nume': ['Ana', 'Bogdan', 'Carmen'],
    'Activ': [True, False, True],
    'Scor': [88, 92, 95]
})

# Mutare coloana 'Scor' la început
coloane = ['Scor'] + [c for c in df.columns if c != 'Scor']
df_inceput = df[coloane]

# Mutare coloana 'ID' la sfârșit
coloane_sfarsit = [c for c in df.columns if c != 'ID'] + ['ID']
df_sfarsit = df[coloane_sfarsit]

# Redenumire explicită
df_renumit = df.rename(columns={'ID': 'Cod', 'Nume': 'Client', 'Activ': 'Status'})

# Redenumire programatică: prefix 'col_'
df_prefix = df.rename(columns=lambda x: f'col_{x}')

# Afisare rezultate
print("Coloana 'Scor' la început:")
print(df_inceput)

print("\nColoana 'ID' la sfârșit:")
print(df_sfarsit)

print("\nRedenumire explicită:")
print(df_renumit)

print("\nRedenumire cu prefix:")
print(df_prefix)
