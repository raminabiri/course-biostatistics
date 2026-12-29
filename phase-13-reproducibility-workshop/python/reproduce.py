"""Audit Phase 13 teaching data: pure standard library, no untracked downloads."""
from pathlib import Path
import csv, json
BASE=Path(__file__).resolve().parents[1]
def load(name):
    with (BASE/"data"/name).open(encoding="utf-8",newline="") as f:
        return list(csv.DictReader(f))
def audit(records):
    ids=[r["patient_id"] for r in records]
    return {"rows":len(records),"unique_ids":len(set(ids)),
            "invalid_arm":[r["patient_id"] for r in records if r["arm"] not in ("0","1")],
            "missing_outcome":sum(r["outcome"]=="" for r in records)}
def estimate(records):
    out={}
    for arm in ("0","1"):
        usable=[r for r in records if r["arm"]==arm and r["outcome"]!=""]
        events=sum(int(r["outcome"]) for r in usable)
        out[arm]={"events":events,"denominator":len(usable),"risk":events/len(usable)}
    out["risk_difference"]=out["1"]["risk"]-out["0"]["risk"]
    return out
def reconstruct():
    pub=load("teaching_publication.csv")
    p={r["arm"]:int(r["events"])/int(r["denominator"]) for r in pub}
    return {"intervention":p["intervention"],"control":p["control"],
            "risk_difference":p["intervention"]-p["control"],
            "risk_ratio":p["intervention"]/p["control"]}
def main():
    clean=load("clean_patients.csv");damaged=load("corrupted_patients.csv")
    visits=load("visits.csv")
    assert len(visits)==481
    assert audit(clean)["unique_ids"]==240
    assert audit(clean)["missing_outcome"]==12
    assert audit(damaged)["invalid_arm"]==["P0028"]
    p=reconstruct();assert abs(p["risk_difference"]-.12)<1e-12
    result={"reference":p,"clean":audit(clean),"damaged":audit(damaged),
            "complete_case":estimate(clean),"corrupted_complete_case":estimate(damaged),
            "visits_rows":len(visits)}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return result
if __name__=="__main__":main()
