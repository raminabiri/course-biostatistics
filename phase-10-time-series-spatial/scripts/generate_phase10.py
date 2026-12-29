#!/usr/bin/env python3
"""Regenerate all four Phase-10 synthetic teaching CSV tables.
No patient, hospital, or real geographic coordinates. Seed: 20261229.
Usage from phase-10-time-series-spatial/: python scripts/generate_phase10.py
Uses Python standard library only. RNG xorshift32 + Knuth Poisson.
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
state = 20261229


def uniform():
    global state
    state ^= (state << 13) & 0xFFFFFFFF
    state ^= state >> 17
    state ^= (state << 5) & 0xFFFFFFFF
    state &= 0xFFFFFFFF
    return (state + 1) / 4294967297


def poisson(lam):
    threshold = math.exp(-lam)
    product = 1.0
    k = 0
    while True:
        k += 1
        product *= uniform()
        if product <= threshold:
            return k - 1


def write(relpath, header, records):
    path = ROOT / relpath
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(records)
    print(path.relative_to(ROOT), len(records))


rows = []
for t in range(1, 73):
    post = int(t >= 37)
    since = max(0, t - 37)
    lam = 25 + 0.12*t + 6*math.sin(2*math.pi*(t%12)/12) - 5*post - 0.05*since
    cases = poisson(lam)
    rows.append([t, post, since, round(lam, 6), cases, 10000 + 10*t])
write("M70-time-series/data/M70_monthly72_synthetic.csv",
      ["month","post","since","truth_lambda","cases","population"], rows)

rows = []
for i in range(16):
    row, col = divmod(i, 4)
    expected = 7 + (3*i)%9
    rr = 1 + .1*row + .35*int(row in (1, 2) and col in (1, 2))
    rows.append([f"A{i+1:02d}", row, col, expected,
                 poisson(expected*rr), round(rr, 6)])
write("M71-disease-mapping-spatial-clusters/data/M71_grid16_synthetic.csv",
      ["area_id","grid_row","grid_col","expected","observed","truth_rr"], rows)

rows = []
for t in range(1, 37):
    for i in range(16):
        row, col = divmod(i,4)
        expected = 10 + (3*i)%8 + int(t%12 in (1, 2, 12))*2
        event = int(19 <= t <= 24 and row in (1,2) and col in (1,2))
        eta = .07*row + .05*col + .14*math.sin(2*math.pi*(t%12)/12) + .65*event
        rows.append([f"A{i+1:02d}",t,expected,
                     poisson(expected*math.exp(eta)),event,row,col,round(eta,6)])
write("M72-spatial-regression-spatiotemporal/data/M72_area_month_panel_synthetic.csv",
      ["area_id","month","expected","cases","truth_outbreak",
       "grid_row","grid_col","truth_log_rr"], rows)

edges = []
for i in range(16):
    row, col = divmod(i,4)
    for dr, dc in ((0,1),(1,0)):
        r,c = row+dr,col+dc
        if r < 4 and c < 4:
            edges.append([f"A{i+1:02d}",f"A{4*r+c+1:02d}",1])
write("M71-disease-mapping-spatial-clusters/data/M71_M72_rook_undirected_edges.csv",
      ["from_area","to_area","adjacent"],edges)
