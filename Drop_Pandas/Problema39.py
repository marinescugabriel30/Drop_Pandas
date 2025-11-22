"""
39) Gap detect: într-o serie temporală, găsește intervalele lipsă mai mari decât o toleranță; listează-le.
"""
import pandas as pd

# Creeaza o serie temporala cu pauze
timp = pd.to_datetime([
    '2025-09-01 08:00',
    '2025-09-01 08:05',
    '2025-09-01 08:10',
    '2025-09-01 08:30',  # gap mare
    '2025-09-01 08:35',
    '2025-09-01 09:00'   # alt gap mare
])

df = pd.DataFrame({'Timp': timp})

# Calculeaza diferenta dintre randuri succesive
df['Delta'] = df['Timp'].diff()

# Seteaza toleranta (ex: 10 minute)
toleranta = pd.Timedelta(minutes=10)

# Detecteaza gap-uri mai mari decat toleranta
gapuri = df[df['Delta'] > toleranta]

# Listeaza intervalele lipsa
gapuri['Interval_lipsa'] = list(zip(df['Timp'].shift(1)[gapuri.index], df['Timp'][gapuri.index]))

# Afiseaza rezultatul
print("Gap-uri detectate:")
print(gapuri[['Interval_lipsa', 'Delta']])
