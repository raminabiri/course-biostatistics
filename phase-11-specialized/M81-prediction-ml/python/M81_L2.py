import csv
from statistics import mean
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
with open("data/M81_L2.csv") as f:
    rows=list(csv.DictReader(f))
train=[r for r in rows if r["center"]=="A"]
test=[r for r in rows if r["center"]=="B"]
def features(rows):
    return [[int(r["age"]),int(r["visits"])] for r in rows]
y=[int(r["event"]) for r in train]
yt=[int(r["event"]) for r in test]
model=make_pipeline(StandardScaler(),LogisticRegression(C=float("inf"),tol=1e-9))
model.fit(features(train),y)
p=model.predict_proba(features(test))[:,1]
base=mean(y)
def brier(probabilities):
    return mean((a-b)**2 for a,b in zip(probabilities,yt))
# Compare by patient ID so a different row order cannot hide a mismatch.
with open("data/M81_reference_predictions.csv") as f:
    reference = {r["id"]: (int(r["event"]), float(r["predicted"])) for r in csv.DictReader(f)}
assert len({r["id"] for r in rows}) == 120
assert len(reference) == len(p) == 60 and sum(yt) == 27 and sum(y) == 17
for row, probability in zip(test, p):
    event, expected = reference[row["id"]]
    assert event == int(row["event"]) and abs(probability - expected) < 1e-6
assert abs(brier(p) - .24764537) < 1e-7
print(base,mean(yt),mean(p),brier([base]*len(yt)),brier(p))
with open("predictions_Python.csv","w",newline="") as f:
    writer=csv.writer(f, lineterminator="\n")
    writer.writerow(["id","event","predicted"])
    writer.writerows(zip((r["id"] for r in test),yt,p))
