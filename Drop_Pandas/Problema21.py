"""
21) Stack/Unstack: transformă un MultiIndex DF din wide în long și invers; verifică indexurile după operații.
"""
import pandas as pd

# Creeaza un DataFrame long cu MultiIndex
index = pd.MultiIndex.from_product([['A', 'B'], ['X', 'Y']], names=['Grup', 'Subgrup'])
df = pd.DataFrame({'Valoare': [10, 20, 30, 40]}, index=index)

print("Original (long):")
print(df)
print("\nIndex:")
print(df.index)

# Transformare din long in wide (unstack)
df_wide = df.unstack()

print("\nWide (dupa unstack):")
print(df_wide)
print("\nIndex:")
print(df_wide.index)

# Revenire din wide in long (stack)
df_long = df_wide.stack(future_stack=True)

print("\nBack to long (dupa stack):")
print(df_long)
print("\nIndex:")
print(df_long.index)
