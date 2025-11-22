"""
17) Apply pe rânduri: calculează scor total din mai multe coloane cu .apply(axis=1); compară cu vectorizare.
"""
import pandas as pd

df = pd.DataFrame({
    'Elev': ['Ana', 'Bogdan', 'Carmen'],
    'Matematica': [80, 90, 75],
    'Informatica': [85, 95, 70],
    'Engleza': [78, 88, 82]
})

# Varianta 1: folosind .apply pe randuri
df['Scor_apply'] = df.apply(lambda row: row['Matematica'] + row['Informatica'] + row['Engleza'], axis=1)

# Varianta 2: vectorizata (mai rapida si mai eficienta)
df['Scor_vector'] = df[['Matematica', 'Informatica', 'Engleza']].sum(axis=1)

print(df)
