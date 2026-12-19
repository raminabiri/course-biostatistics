"""Concordance for a single, prespecified measurement in UCI WDBC."""
from pathlib import Path
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1]/'data/uci_bc.csv')
assert d.notna().all().all() and set(d.diagnosis)=={'M','B'}
m = d.loc[d.diagnosis=='M','radius_mean'].to_numpy()
b = d.loc[d.diagnosis=='B','radius_mean'].to_numpy()
diff = m[:,None]-b
wins, ties = (diff>0).sum(), (diff==0).sum()
print('n, M, B',len(d),len(m),len(b))
print('pairs, wins, ties, AUC',diff.size,wins,ties,(wins+ties/2)/diff.size)
