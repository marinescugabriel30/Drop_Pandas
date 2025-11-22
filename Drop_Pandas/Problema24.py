"""
24) merge_ordered: ordonează și combină două tabele pe o cheie comună; umple lipsuri cu method='ffill'.
"""
import pandas as pd

# Tabelul principal: evenimente
df_evenimente = pd.DataFrame({
    'data': pd.to_datetime(['2025-01-01', '2025-01-03', '2025-01-05']),
    'valoare': [100, 200, 150]
})

# Tabelul secundar: starea sistemului
df_stare = pd.DataFrame({
    'data': pd.to_datetime(['2025-01-01', '2025-01-04']),
    'status': ['OK', 'FAIL']
})

# Merge ordered cu umplere lipsuri
rezultat = pd.merge_ordered(
    df_evenimente,
    df_stare,
    on='data',
    how='outer',
    fill_method='ffill'
)

print(rezultat)
