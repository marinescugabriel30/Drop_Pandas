"""
23) merge_asof: îmbină serii pe time-key apropiate; setează toleranță și direcție (backward/forward).
"""
import pandas as pd

# Creeaza seria principala (ex. tranzactii)
df_tranzactii = pd.DataFrame({
    'timp': pd.to_datetime(['2025-01-01 10:00', '2025-01-01 10:05', '2025-01-01 10:10']),
    'valoare': [100, 200, 150]
})

# Creeaza seria secundara (ex. curs valutar)
df_curs = pd.DataFrame({
    'timp': pd.to_datetime(['2025-01-01 09:59', '2025-01-01 10:03', '2025-01-01 10:07']),
    'curs': [4.95, 4.96, 4.97]
})

# Sorteaza ambele serii dupa timp (obligatoriu)
df_tranzactii.sort_values('timp', inplace=True)
df_curs.sort_values('timp', inplace=True)

# Merge_asof cu directie backward si toleranta de 3 minute
rezultat = pd.merge_asof(
    df_tranzactii,
    df_curs,
    on='timp',
    direction='backward',
    tolerance=pd.Timedelta('3min')
)

print(rezultat)
