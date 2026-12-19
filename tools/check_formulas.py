"""Index expressions in lesson text and recompute each documented two-operand hand result."""
import argparse
import csv
from decimal import Decimal
from operator import add, sub, mul, truediv
import re
from check_course import ROOT, modules

NUM = r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?'
OPS = {'+':add,'−':sub,'×':mul,'÷':truediv}
HAND = re.compile(rf'`({NUM}) ([+−×÷]) \(({NUM})\) ≈ ({NUM})`')
LOG = re.compile(rf'^left ({NUM})\nright ({NUM})\nresult ({NUM})$',re.M)
HINT = re.compile(r'[=≈≠≥≤√∑Σ∏∫÷×±²³]|\\(?:frac|sqrt|sum|log|begin|\[|\()|\$[^$]+\$|'
                  r'(?<!\w)(?:exp|ln|log\d*|sqrt|var|cov|mean|sd|sum)\s*\(|'
                  r'\d\s*[-+*/^−]\s*\d|فرمول|معادله', re.I)


def rounded_equal(x, displayed):
    return abs(x-Decimal(displayed)) <= max(Decimal('1e-14'),abs(x)*Decimal('5.1e-8'))


def verify_hand(module):
    text = (module/'lessons/README.md').read_text()
    block = text.split('## محاسبه با دادهٔ کارگاه\n',1)[1].split('\n## ',1)[0]
    a, op, b, result = HAND.search(block).groups()
    left,right,actual = map(Decimal, LOG.search((module/'RUNS.md').read_text()).groups())
    calculated = OPS[op](left,right)
    if not all(rounded_equal(x,y) for x,y in [(left,a),(right,b),(calculated,result)]):
        raise ValueError(f'{module.name}: mismatch between text and log')
    if abs(calculated-actual)>max(Decimal('1e-12'),abs(actual)*Decimal('1e-12')):
        raise ValueError(f'{module.name}: operation differs from recorded output')


def candidates(module):
    for path in sorted((module/'lessons').glob('*.md')):
        hand=False
        for line_num,line in enumerate(path.read_text().splitlines(),1):
            if line.startswith('## '):
                hand=line=='## محاسبه با دادهٔ کارگاه'
            clean = re.sub(r'</?(?:a|div|span|br|sup|sub|em|strong)\b[^>\n]*>|\]\([^)]*\)|https?://\S+', ' ',line).strip()
            if HINT.search(clean):
                checked = path.name == 'README.md' and hand and HAND.fullmatch(clean)
                # Keep spreadsheet expressions inert when opening the TSV in Excel.
                source = line.strip().replace(chr(9), ' ')
                if source.startswith(('=', '+', '-', '@')):
                    source = "'" + source
                yield [module.name[:3],str(path.relative_to(ROOT)),line_num,
                       'تطبیق حساب با RUNS' if checked else '[نیاز به بازبینی: تطبیق با منبع و کد]',source]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inventory',action='store_true')
    args=parser.parse_args()
    for module in modules:
        verify_hand(module)
    print(len(modules),'hand calculations checked')
    if args.inventory:
        rows=[row for module in modules for row in candidates(module)]
        target=ROOT/'reports/formula_review.tsv'
        target.parent.mkdir(exist_ok=True)
        with target.open('w',newline='',encoding='utf-8') as out:
            writer=csv.writer(out,delimiter='\t',lineterminator='\n')
            writer.writerow(['ماژول','فایل','سطر','وضعیت وارسی خودکار','متن'])
            writer.writerows(rows)
        print(len(rows),'candidate lines including duplicates and prose')


if __name__=='__main__':
    main()
