"""Reconstruct the risk set before each event from the UCI follow-up."""
from pathlib import Path
import pandas as pd

d = pd.read_csv(Path(__file__).resolve().parents[1]/'data/uci_hf.csv')
assert d.notna().all().all() and set(d.DEATH_EVENT)=={0,1}
print('n, deaths, censored',len(d),d.DEATH_EVENT.sum(),(1-d.DEATH_EVENT).sum())
survival = 1.
for t,g in d[d.time<=90].groupby('time'):
    risk = (d.time>=t).sum()
    events = g.DEATH_EVENT.sum()
    survival *= 1-events/risk
    if t==d.time.min():
        print('first day, risk, deaths, survival',t,risk,events,survival)
print('day 90 survival, risk before 90',survival,(d.time>=90).sum())
