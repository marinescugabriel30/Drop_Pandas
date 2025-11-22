"""
9) GroupBy agregări: grupare pe o coloană; calculează count, mean, min, max pe numerică; reset_index().
"""
import pandas as pd

df = pd.DataFrame({
    'Nume': ['Ana', 'Bogdan', 'Carmen', 'Daria', 'Emil'],
    'Varsta': [23, 35, 29, 22, 35],
    'Oras': ['Cluj', 'Bucuresti', 'Cluj', 'Iasi', 'Bucuresti']
})

# Grupare pe coloana 'Oras' si agregare pe 'Varsta'
rezultat = df.groupby('Oras')['Varsta'].agg(['count', 'mean', 'min', 'max']).reset_index()

print(rezultat)
