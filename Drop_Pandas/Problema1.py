"""
1) Series de bază: creează un Series cu index personalizat; selectează prin etichete și poziții; describe().
"""
from pydoc import describe

import pandas as pd
from pandas.conftest import index

s = pd.Series([10, 20, 30, 40], index=['a', 'b', 'c', 'd'])
print(s)
print(s.loc[['a', 'c']]) #selectare prin etichete
print(s.iloc[[0, 2]]) #selectare prin pozitii
print(describe(s))