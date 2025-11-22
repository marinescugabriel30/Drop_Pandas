"""
34) String methods: curăță o coloană text (strip, lower, replace, extract regex); numără apariții cheie.
"""
import pandas as pd

# Creeaza un DataFrame de exemplu
df = pd.DataFrame({
    'Comentariu': [
        '  Produs excelent!  ',
        'livrare RAPIDA si produs bun',
        'Pret bun, livrare ok',
        '  produs defect  ',
        'excelent, recomandat!'
    ]
})

# Curata textul
df['Curat'] = (
    df['Comentariu']
    .str.strip()
    .str.lower()
    .str.replace('!', '', regex=False)
)

# Extrage cu regex: primul cuvant
df['Primul_cuvant'] = df['Curat'].str.extract(r'^(\w+)')

# Numarare aparitii ale cuvantului "produs"
aparitii = df['Curat'].str.contains('produs').sum()

# Afiseaza rezultatul
print(df)
print(f"\nNumar aparitii 'produs': {aparitii}")
