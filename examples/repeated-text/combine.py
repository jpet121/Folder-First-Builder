#!/usr/bin/env python3
"""Synthetic example: combine local UTF-8 text, with no model/network calls."""
from pathlib import Path
import argparse


def combine(source, output):
    source = Path(source).resolve()
    output = Path(output).resolve()
    if not source.is_dir():
        raise ValueError('Input directory is missing.')
    if output == source or source in output.parents:
        raise ValueError('Output must be outside the input directory.')
    files = sorted(source.glob('*.txt'), key=lambda p: p.name)
    if not files:
        raise ValueError('No text inputs.')
    if any(p.is_symlink() or not p.is_file() for p in files):
        raise ValueError('Only regular text inputs are supported.')
    content = '\n\n'.join('## %s\n\n%s' % (p.name, p.read_text(encoding='utf-8').strip()) for p in files) + '\n'
    with output.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(content)
    return len(files)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source')
    parser.add_argument('output')
    args = parser.parse_args()
    try:
        print('Combined %d files.' % combine(args.source, args.output))
    except (OSError, ValueError, UnicodeError) as error:
        parser.exit(1, str(error) + '\n')
