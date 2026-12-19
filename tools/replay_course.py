"""Run workshop scripts in disposable module copies and verify recorded hand examples."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from check_course import modules


def replay(module, ml_python):
    with tempfile.TemporaryDirectory(prefix=module.name[:3]+'-') as tmp:
        root = Path(tmp)/module.name
        shutil.copytree(module, root)
        env = dict(os.environ, MPLCONFIGDIR=tmp, MPLBACKEND='Agg', OPENBLAS_NUM_THREADS='1')
        counts = []
        for pattern in ('python/*.py', 'r/*.R', 'figures/*.py'):
            scripts = sorted(root.glob(pattern))
            counts.append(len(scripts))
            for path in scripts:
                python = ml_python if path.name == 'M81_L2.py' else sys.executable
                cmd = ['Rscript','--vanilla'] if path.suffix == '.R' else [python]
                # Some older workshops resolve relative paths from python/ or r/.
                for cwd in (root, path.parent):
                    result = subprocess.run([*cmd, str(path)], cwd=cwd, env=env,
                                            capture_output=True, text=True, timeout=120)
                    if result.returncode == 0:
                        break
                else:
                    raise RuntimeError(f'{module.name}/{path.relative_to(root)}\n{result.stderr}')
                if path.name == 'hand_check.py':
                    if result.stdout.strip() not in (root/'RUNS.md').read_text():
                        raise ValueError(f'{module.name} hand calculation differs from RUNS.md')
                if path.parent.name == 'figures':
                    for ext in ('svg','png'):
                        stems = [f'paired-{i}' for i in range(1,4)] if path.stem=='paired' else [path.stem]
                        for stem in stems:
                            output = path.with_name(stem+'.'+ext)
                            if not output.stat().st_size:
                                raise ValueError(f'Empty figure {output}')
        return counts


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ids', nargs='*', help='Optional list such as M18 M19')
    parser.add_argument('--jobs', type=int, default=2)
    parser.add_argument('--ml-python', default=sys.executable, help='Interpreter with scikit-learn for M81')
    args = parser.parse_args()
    chosen = [p for p in modules if not args.ids or p.name[:3] in args.ids]
    unknown = set(args.ids) - {p.name[:3] for p in chosen}
    if unknown:
        parser.error(f'Unknown modules {unknown}')
    with ThreadPoolExecutor(args.jobs) as pool:
        results = list(pool.map(lambda p: replay(p, args.ml_python), chosen))
    print(len(chosen), 'modules. Counts for Python, R, figures:', *map(sum,zip(*results)))
