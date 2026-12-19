"""Audit the local reading path, paired exercise IDs, data and M81/M82 outputs."""
from pathlib import Path
from functools import lru_cache
from urllib.parse import unquote
import csv
import json
import math
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
modules = sorted(ROOT.glob("phase-??-*/M[0-9][0-9]-*"), key=lambda m: m.name)
assert [m.name[:3] for m in modules] == [f"M{i:02}" for i in range(1, 83)]
tools = ("excel", "spss", "prism", "r", "python")


@lru_cache(None)
def anchors(file):
    text = file.read_text(encoding="utf-8")
    explicit = set(re.findall(r'<a (?:id|name)="([^"]+)"', text))
    headings = re.findall(r"^#+ (.+)$", text, re.M)
    return explicit | {re.sub(r"[^\w\s-]", "", h).lower().strip().replace(" ", "-")
                       for h in headings}


def exercise_ids(module, folder):
    pattern = "module.md" if module.name[:3] <= "M48" else "L*.md"
    items = set()
    for file in (module / folder).glob(pattern):
        text = file.read_text(encoding="utf-8")
        items.update(re.findall(r"M\d{2}-(?:L\d+-)?E\d+", text))
    assert all(item.startswith(module.name[:3] + "-") for item in items)
    return items


def check_links():
    count = 0
    docs = [*ROOT.glob("phase-??-*/**/*.md"), *ROOT.glob("*.md"),
            *ROOT.glob("tracks/*.md"), *ROOT.glob("resources/*.md")]
    for file in docs:
        for url in re.findall(r"\]\(([^)\s]+)\)", file.read_text(encoding="utf-8")):
            if ":" in url:
                continue
            path, _, fragment = unquote(url).partition("#")
            target = (file.parent / path).resolve() if path else file
            assert target.is_relative_to(ROOT) and target.exists(), (file, url)
            if fragment and target.suffix == ".md":
                assert fragment in anchors(target), (file, url)
            count += 1
    return count


def rows(file):
    with file.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def check_results():
    module = modules[80]
    ref = rows(module / "data/M81_reference_predictions.csv")
    raw = rows(module / "data/M81_L2.csv")
    cases = {r["id"]: int(r["event"]) for r in raw if r["center"] == "B"}
    assert len(cases) == len(ref) == 60 and sum(cases.values()) == 27
    assert len({r["id"] for r in ref}) == 60
    for program in ("Python", "R"):
        output = rows(module / f"predictions_{program}.csv")
        observed = {r["id"]: r for r in output}
        assert len(output) == 60 and observed.keys() == cases.keys()
        errors = []
        for r in ref:
            key = r["id"]
            assert cases[key] == int(r["event"]) == int(observed[key]["event"])
            errors.append(abs(float(r["predicted"]) - float(observed[key]["predicted"])))
        assert max(errors) < 1e-6
        print(program, "M81 max probability error", max(errors))
    notebook = json.loads((modules[81] / "report.ipynb").read_text())
    output = notebook["cells"][1]["outputs"][0]["text"]
    assert math.isclose(float("".join(output).splitlines()[0].split()[-1]), 1/3)


def check_calc(directory):
    from openpyxl import load_workbook
    total = 0
    for m in modules:
        for source in m.rglob("*.xlsx"):
            file = directory / source.name
            book = load_workbook(file, data_only=True)
            for sheet in book:
                for row in sheet:
                    for cell in row:
                        assert cell.data_type != "e", (file, sheet.title, cell.coordinate)
            total += 1
    for name, sheet, expected in [
        ("M81_validation", "Pairs", {"D6": .325, "C12": .75, "B14": .15, "B15": .85}),
        ("M81_validation", "Validation", {"B62": .45, "C62": 17/60, "D62": .24764537,
                                          "E62": .27527778}),
        ("M82_report", "Result", {"D2": .5, "D3": 1/6, "D4": 1/3}),
    ]:
        table = load_workbook(directory / (name + ".xlsx"), data_only=True)[sheet]
        for cell, value in expected.items():
            assert math.isclose(table[cell].value, value, abs_tol=1e-7), (name, sheet, cell)
    print(total, "Calc exports without spreadsheet error cells")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are active")
    lessons = pairs = datasets = 0
    for module in modules:
        assert (module / "lessons/README.md").is_file()
        guides = [{f.name for f in (module / t).glob("L*.md")} for t in tools]
        assert guides[0] and all(g == guides[0] for g in guides), module
        lessons += len(guides[0])
        questions = exercise_ids(module, "exercises")
        answers = exercise_ids(module, "solutions")
        assert questions == answers and len(questions) >= 30, module
        pairs += len(questions)
        files = list((module / "data").glob("*.csv"))
        assert files, module
        for file in files:
            with file.open(encoding="utf-8-sig", newline="") as stream:
                records = list(csv.reader(stream, strict=True))
            assert len(records) > 1 and len({len(r) for r in records}) == 1, file
            datasets += 1
        for file in module.rglob("*.xlsx"):
            with zipfile.ZipFile(file) as workbook:
                assert workbook.testzip() is None, file
    print(lessons, "five-tool sections,", pairs, "paired IDs,", datasets, "CSV files")
    print(check_links(), "local Markdown links checked")
    check_results()
    if len(sys.argv) > 1:
        check_calc(Path(sys.argv[1]))
