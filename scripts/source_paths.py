"""Resolve current and pre-move paths for the shared Python sources."""

from pathlib import Path


PYTHON_DIRECTORY = 'python'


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
