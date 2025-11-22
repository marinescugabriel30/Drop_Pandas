"""
22) Melt: din format wide în long cu pd.melt; recuperează apoi cu pivot.
"""
import pandas as pd

# Creeaza un DataFrame wide
df_wide = pd.DataFrame({
    'ID': [1, 2, 3],
    'Math': [80, 90, 85],
    'English': [75, 88, 82]
})

print("Wide:")
print(df_wide)

# Transformare wide → long
df_long = pd.melt(df_wide, id_vars='ID', var_name='Disciplina', value_name='Scor')

print("\nLong:")
print(df_long)

# Recuperare long → wide
df_reconstruit = df_long.pivot(index='ID', columns='Disciplina', values='Scor').reset_index()

print("\nReconstruit (wide):")
print(df_reconstruit)
