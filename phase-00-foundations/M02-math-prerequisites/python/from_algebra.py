"""Small arithmetic examples based on the first clinic and gene records."""
from pathlib import Path
import csv
from math import log2

root=Path(__file__).resolve().parents[1]/'data'
with (root/'M02_clinic.csv').open() as f:
    rows=list(csv.DictReader(f))[:3]
ages=[int(row['age']) for row in rows]
print('ages, sum, mean',ages,sum(ages),sum(ages)/len(ages))
print('at least 40',sum(x>=40 for x in ages),len(ages))
print('above 40',sum(x>40 for x in ages),len(ages))
print('squares, square of sum',sum(x*x for x in ages),sum(ages)**2)
print('centered', [x-sum(ages)/len(ages) for x in ages])
with (root/'M02_genes.csv').open() as f:
    gene=next(csv.DictReader(f))
ratio=float(gene['treated'])/float(gene['control'])
print(gene,ratio,log2(ratio),2**log2(ratio),log2(1/ratio))
print('doublings',[(x,2**x) for x in range(-1,5)])
print('f(x)=x/10',[(x,x/10) for x in ages])
