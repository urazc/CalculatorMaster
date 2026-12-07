#!/usr/bin/env python3
"""Build a self-contained static site from this repository's operation files.

Run from anywhere: python3 calculator_web/build_site.py --output /path/to/empty-site
No third-party packages are required by this build step.
"""
import argparse
from pathlib import Path
import shutil
import sys
import zipfile

WEB = Path(__file__).resolve().parent
REPO = WEB.parent
OPERATIONS = REPO / 'operations'
SITE_FILES = ('index.html', 'style.css', 'app.js', 'runtime.js',
              'python-worker.mjs', 'browser_engine.py', 'world.png', 'lab-cover.png')


def build(output):
    if not OPERATIONS.is_dir():
        raise ValueError('Could not find the operations folder in the repository root.')
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise ValueError('The output must be a new or empty directory.')
    output.mkdir(parents=True, exist_ok=True)
    for name in SITE_FILES:
        source = WEB / name
        if not source.is_file():
            raise ValueError(f'Missing website file: {name}')
        shutil.copy2(source, output / name)
    paths = sorted(path for path in OPERATIONS.rglob('*.py')
                   if path.is_file() and not path.is_symlink()
                   and not any(part.startswith('.') or part == '__pycache__'
                               for part in path.relative_to(OPERATIONS).parts))
    if not paths:
        raise ValueError('No Python operation files were found.')
    with zipfile.ZipFile(output / 'operations.zip', 'w', compression=zipfile.ZIP_STORED) as archive:
        for path in paths:
            archive.write(path, 'operations/' + path.relative_to(OPERATIONS).as_posix())
        if not (OPERATIONS / '__init__.py').is_file():
            archive.writestr('operations/__init__.py', '')
    print(f'Built {output} using {len(paths)} Python operation files.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, help='A new or empty output directory')
    args = parser.parse_args()
    try:
        build(Path(args.output).resolve())
    except (OSError, ValueError) as error:
        print(f'Could not build the site: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
