"""Locate shared Python sources and assign research sources to round folders."""

from pathlib import Path
import re


PYTHON_DIRECTORY = 'python'
RESEARCH_ARCHIVE = Path('research/rounds')


def round_number(filename: str) -> int | None:
    match = re.search(r'[-_](\d+)(?=[-_]|\.py$)', filename)
    return int(match[1]) if match else None


def research_archive_path(path: Path) -> Path | None:
    if path.parent != RESEARCH_ARCHIVE.parent or path.suffix != '.py':
        return None
    number = round_number(path.name)
    folder = f'round-{number:03}' if number is not None else 'unnumbered'
    return RESEARCH_ARCHIVE / folder / path.name


def resolve_source(root: Path, name: str) -> Path:
    relative = Path(name)
    path = root / relative
    if relative.parent == Path('.') and relative.suffix == '.py' and not (path.exists() or path.is_symlink()):
        relocated = root / PYTHON_DIRECTORY / relative
        if relocated.is_file():
            path = relocated
    path = path.resolve()
    if not path.is_relative_to(root):
        raise ValueError(f'Reference is outside the repository: {name}')
    return path
