import importlib
import os
import pkgutil

_READERS = {}


def reader(*extensions):
    """Decorator: function ko file extension(s) ke liye register karta hai."""
    def wrap(fn):
        for ext in extensions:
            _READERS[ext.lower()] = fn
        return fn
    return wrap


def supported_extensions() -> list[str]:
    return sorted(_READERS)


def read_upload(raw: bytes, filename: str) -> str:
    ext = os.path.splitext(filename)[1].lower()
    fn = _READERS.get(ext)
    if not fn:
        raise ValueError("Supported files: " + ", ".join(supported_extensions()))
    return fn(raw)


# Is folder ki saari reader files apne aap import ho jaati hain
for _m in pkgutil.iter_modules(__path__):
    importlib.import_module(f"{__name__}.{_m.name}")