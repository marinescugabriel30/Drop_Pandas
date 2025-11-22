"""
2) DataFrame din dict: construiește DF din dict de liste; reordonează coloane; adaugă coloană derivată.
"""
import pandas as pd
#dictionar de liste
data = {
    'Nume': ['Ana', 'Bogdan', 'Carmen'],
    'Varsta': [23, 35, 29],
    'Oras': ['Cluj', 'Bucuresti', 'Iasi']
}
#dataframe
df = pd.DataFrame(data)
df = df[['Oras', 'Nume', 'Varsta']] #reordonare coloane
df['Lungime Nume'] = df['Nume'].apply(len) #coloana derivata
print(df)