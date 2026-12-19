"""Generate the Persian depth inventory from the working tree."""
import argparse
import re
from check_course import ROOT, modules, exercise_ids

LEVELS = ('مقدماتی', 'متوسط', 'پیشرفته')


def read(path):
    return path.read_text(encoding='utf-8')


def metrics(path):
    body = read(path)
    figures = len(re.findall(r'!\[[^\]]*\]\(|<img\b|^`{3}mermaid', body, re.M | re.I))
    headings = re.findall(r'^#+\s+(.+)$', body, re.M)
    levels = [int(any(level in h for h in headings)) for level in LEVELS]
    clean = re.sub(r'`{3}.*?`{3}|<[^>\n]+>|\]\([^)]*\)', ' ', body, flags=re.S)
    math = re.compile(r'\$\$.*?\$\$|\\\[.*?\\\]|\\\(.*?\\\)|\$[^$\n]+\$', re.S)
    explicit = len(math.findall(clean))
    # Count candidate lines separately from delimited math.
    candidates = sum(bool(re.search(r'[√∑Σ÷×≈²³]|=\s*[A-Za-z(]|\d\s*[/+−*]\s*\d', line))
                     for line in math.sub(' ', clean).splitlines())
    return len(body.split()), figures, explicit, candidates, *levels


def videos(module):
    ids = set()
    for path in module.rglob('*'):
        if path.suffix in ('.md', '.json'):
            ids.update(re.findall(r'(?:youtube\.com/(?:watch\?v=|embed/|shorts/)|youtu\.be/)([\w-]{11})|'
                                  r'https?://(pyvideo\.org/[^\s)"?#]+)', read(path)))
    return len(ids)


def audit(module):
    pages = sorted((module / 'lessons').glob('*.md'))
    details = [(p, metrics(p)) for p in pages]
    words, figs, formulas, lines, *levels = map(sum, zip(*(v for _, v in details)))
    q = exercise_ids(module, 'exercises')
    a = exercise_ids(module, 'solutions')
    return (words / len(pages), module.name[:3], words, len(pages), figs, formulas, lines,
            *levels, len(q), len(a), len(q-a), videos(module), details)


def link(path, label):
    return f'[{label}](../{path.relative_to(ROOT)})'


def row(values):
    return '| ' + ' | '.join(map(str, values)) + ' |'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--current', action='store_true', help='Keep the initial baseline report')
    current = parser.parse_args().current
    rows = sorted(map(audit, modules))
    pages = sorted((v[0], code, p, v) for _, code, *_, details in rows for p, v in details)
    output = ['# ممیزی عمق درس‌ها', '',
              f'{len(rows)} ماژول و {len(pages)} صفحهٔ درس بررسی شد. '
              f'{sum(r[4] == 0 for r in rows)} ماژول و {sum(v[1] == 0 for *_, v in pages)} صفحه شکل ندارند. '
              f'{sum(r[-2] < 2 for r in rows)} ماژول کمتر از دو فیلم شناسایی‌شده دارند.', '',
              'بازسازی با `python3 tools/depth_audit.py` از ریشهٔ مخزن. دامنه طبق PROGRESS از M01 تا M82 است. M83 تا M89 در نقشهٔ دوره بیرون این دامنه‌اند.', '',
              '- اولویت با میانگین کمتر واژه در هر صفحه است. در تساوی، شناسه تعیین‌کننده است. شمارش با جداسازی روی فاصله‌های سفید، همراه نشانه‌های Markdown است. صفحهٔ یکپارچه و فایل‌های L جدا شمرده می‌شوند و همپوشانی متن دارند. این شاخص فقط طول متن را می‌سنجد.',
              '- شکل شمار درج تصویر Markdown، برچسب img و بلوک Mermaid است. فرمول شمار عبارت‌های محصور در نشانه‌های ریاضی دلار یا پرانتز و کروشهٔ LaTeX است. «سطر احتمالی» سطر دارای نشانهٔ محاسبه بیرون این عبارت‌هاست. [نیاز به بازبینی: فرمول‌های متنی با محاسبه و عدد گزارش‌شده همپوشانی دارند.]',
              '- هر ستون سطح، شمار صفحه‌هایی است که نام آن سطح در تیتر آمده است. در جدول صفحه‌ها ۱ نشانهٔ وجود تیتر است. کیفیت توضیح بررسی نشده است.',
              '- تمرین و پاسخ بر پایهٔ شناسه‌های یکتای بانک اصلی طبق check_course.py است. تا M48 فایل module.md و پس از آن فایل‌های L ملاک‌اند. بی‌پاسخ یعنی شناسهٔ پرسش در پاسخ‌ها پیدا نشد.',
              '- فیلم شمار شناسه‌های یکتای مستقیم YouTube و نشانی‌های PyVideo در Markdown و JSON کل ماژول است. فهرست پخش و نمایهٔ ناشر شمرده نشده‌اند. پیوندها در این مرحله بازبینی نشده‌اند.', '',
              '## ترتیب پیشنهادی ماژول‌ها', '',
              '| رتبه | ماژول | میانگین | کل واژه | صفحه | شکل | فرمول | سطر احتمالی | مقدماتی | متوسط | پیشرفته | تمرین | پاسخ | بی‌پاسخ | فیلم |',
              '|' + '---|' * 15]
    for i, (avg, code, *counts, details) in enumerate(rows, 1):
        output.append(row([i, link(details[0][0].parent / 'README.md', code), f'{avg:.1f}', *counts]))
    output.extend(['', '## صفحه‌ها از کوتاه به بلند', '',
                   '| صفحه | واژه | شکل | فرمول | سطر احتمالی | مقدماتی | متوسط | پیشرفته |',
                   '|' + '---|' * 8])
    for _, code, p, values in pages:
        output.append(row([link(p, code + '-' + p.stem.split('-')[0]), *values]))
    if current:
        output[0] += ' پس از افزودن کارگاه‌ها'
        output[4] = output[4].replace('depth_audit.py', 'depth_audit.py --current')
        output.insert(5, '\nتمرین‌های تکمیلی با شناسه‌های IDEA، HAND، FIG و PUBLIC جداگانه با `python3 tools/check_answers.py` بررسی می‌شوند. شکل‌های مشترک در چند صفحه تکرار شده‌اند.')
    target = ROOT / 'reports' / ('depth_current.md' if current else 'depth_audit.md')
    target.parent.mkdir(exist_ok=True)
    target.write_text('\n'.join(output) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
