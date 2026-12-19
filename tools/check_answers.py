"""Find unpaired question headings in both the current and older banks."""
import re
from check_course import modules, exercise_ids

ID = re.compile(r'^#+ +(?:حل |پاسخ )?\**`?(M\d\d-(?:L\d+-)?(?:FIG|IDEA|HAND|PUBLIC|E\d+|\d+-\d+))\b', re.I | re.M)


def headings(folder):
    result = set()
    for path in folder.rglob('*.md'):
        text = path.read_text(encoding='utf8')
        matches = list(ID.finditer(text))
        for index, match in enumerate(matches):
            end = matches[index+1].start() if index+1 < len(matches) else len(text)
            if folder.name == 'solutions':
                body = text[match.end():end].partition('\n')[2]
                body = re.sub(r'<[^>]+>|\[[^]]*\]\([^)]+\)|^#+.*$', '', body, flags=re.M)
                if not re.search(r'[a-zA-Zآ-ی0-9۰-۹]', body):
                    continue
            result.add(match.group(1).upper())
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
