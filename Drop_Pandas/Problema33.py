"""
33) Eval & query: folosește .eval și .query pentru filtrări/coloane derivate; compară cu exprimări clasice.
"""
import pandas as pd

df = pd.DataFrame({
    'Pret': [100, 150, 200, 250],
    'Discount': [10, 20, 15, 25]
})

#Varianta cu .eval() – expresie derivata
df.eval('Pret_final = Pret - Discount', inplace=True)

#Varianta cu .query() – filtrare
df_filtrat = df.query('Pret_final >= 200')

#Echivalent clasic fara eval/query
df['Pret_final_clasic'] = df['Pret'] - df['Discount']
df_filtrat_clasic = df[df['Pret_final_clasic'] >= 200]

#Afiseaza rezultatele
print("Cu .eval si .query:")
print(df_filtrat)

print("\nVarianta clasica:")
print(df_filtrat_clasic)
