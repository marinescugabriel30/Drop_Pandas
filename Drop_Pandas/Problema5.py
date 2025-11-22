"""
5) Sort multi-cheie: sortează după două coloane cu ascending diferit; stabilește stable sort.
"""
import pandas as pd

# Creeaza un DataFrame de exemplu
df = pd.DataFrame({
    'Nume': ['Ana', 'Bogdan', 'Carmen', 'Daria', 'Emil'],
    'Varsta': [23, 35, 29, 22, 35],
    'Oras': ['Cluj', 'Bucuresti', 'Cluj', 'Iasi', 'Bucuresti']
})

# Sorteaza dupa doua coloane:
# - 'Oras' crescator
# - 'Varsta' descrescator
# Foloseste sortare stabila (mergesort)
df_sortat = df.sort_values(
    by=['Oras', 'Varsta'],
    ascending=[True, False],
    kind='mergesort'
)

# Afiseaza rezultatul
print(df_sortat)
