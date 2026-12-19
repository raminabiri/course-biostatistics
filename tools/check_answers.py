"""Find unpaired question headings in both the current and older banks."""
import re
from check_course import modules, exercise_ids

ID = re.compile(r'^#+ +(?:حل |پاسخ )?\**`?(M\d\d-(?:L\d+-)?(?:E\d+|\d+-\d+))\b', re.I | re.M)


def headings(folder):
    result = set()
    for path in folder.rglob('*.md'):
        result.update(m.upper() for m in ID.findall(path.read_text(encoding='utf8')))
    return result


if __name__ == '__main__':
    missing = []
    total = 0
    for module in modules:
        questions = headings(module / 'exercises') | exercise_ids(module, 'exercises')
        answers = headings(module / 'solutions')
        missing.extend(sorted(questions - answers))
        total += len(questions)
    print(total, 'questions,', len(missing), 'missing')
    for item in missing:
        print(item)
    raise SystemExit(bool(missing))
