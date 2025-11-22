"""
12) Merge (join): alătură două tabele (left join); indicator=True pentru rânduri fără potrivire.
"""
import pandas as pd

df1 = pd.DataFrame({
    'ID': ['001', '002', '003', '004'],
    'Nume': ['Ana', 'Bogdan', 'Carmen', 'Daria']
})

# Creeaza al doilea DataFrame (tabel secundar)
df2 = pd.DataFrame({
    'ID': ['001', '003', '005'],
    'Oras': ['Cluj', 'Iasi', 'Timisoara']
})

# Alatura tabelele cu left join si indicator
df_merge = pd.merge(
    df1,
    df2,
    on='ID',
    how='left',
    indicator=True  # adauga coloana '_merge'
)

print(df_merge)
