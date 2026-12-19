"""Reconstruct cumulative contrasts from the original category counts."""
import csv
from math import exp
from pathlib import Path
with (Path(__file__).resolve().parents[1]/'data/M51_counts.csv').open() as f:
    rows=list(csv.reader(f))[1:]
odds=[]
for label,*counts in rows:
    a,b,c=map(int,counts)
    odds.append(((b+c)/a,c/(a+b)))
    print(label,a,b,c,a+b+c,odds[-1],b/a,c/a)
print('B vs A',*[y/x for x,y in zip(*odds)])
print('common odds from R coefficient',exp(.7428791))
