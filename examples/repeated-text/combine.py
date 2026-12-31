"""Join immediate UTF-8 text files by filename. Choose an unused output outside the source."""
import argparse
import stat
from pathlib import Path


def combine(source, output):
    folder, dest = Path(source), Path(output)
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError('Choose a direct input folder.')
    target = dest.resolve()
    if folder.resolve() in (target, *target.parents):
        raise ValueError('Choose an output outside the input folder.')
    sections = []
    for path in sorted(folder.glob('*.txt'), key=lambda item: item.name):
        info = path.lstat()
        if not stat.S_ISREG(info.st_mode) or getattr(info, 'st_file_attributes', 0) & 1024:
            raise ValueError('Use regular text files only.')
        body = path.read_text(encoding='utf8')
        # One terminal LF is supplied by the separator or final newline.
        if body.endswith('\n'):
            body = body[:-1]
        sections.append(f'## {path.name}\n\n' + body)
    if not sections:
        raise ValueError('Supply at least one .txt file.')
    with dest.open('xb') as stream:
        stream.write(('\n\n'.join(sections)+'\n').encode('utf8'))
    return len(sections)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source')
    parser.add_argument('output')
    args = parser.parse_args()
    try:
        print(f'Combined {combine(args.source, args.output)} files.')
    except (ValueError, OSError) as exc:
        parser.exit(1, str(exc)+'\n')
