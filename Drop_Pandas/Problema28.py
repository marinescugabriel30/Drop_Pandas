"""
28) Time zone: parsează datetime cu tz; convertește între fusuri orare; normalizează la miezul nopții.
"""
import pandas as pd
import pytz

# Creeaza un datetime cu fus orar UTC
dt_utc = pd.Timestamp('2025-09-24 19:04', tz='UTC')
print("Original UTC:", dt_utc)

# Convertește în Europe/Bucharest
dt_bucharest = dt_utc.tz_convert('Europe/Bucharest')
print("Convertit în Bucharest:", dt_bucharest)

# Normalizează la miezul nopții în Bucharest
dt_normalizat = dt_bucharest.normalize()
print("Normalizat la miezul nopții:", dt_normalizat)
