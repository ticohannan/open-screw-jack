# Text files are read and written as UTF-8 on every platform: Windows otherwise uses its code page, which has no
# check mark or degree sign, and a page written there would differ from one written on Linux.
import pathlib as _pl

_wt, _rt = _pl.Path.write_text, _pl.Path.read_text


def _write_text(self, data, encoding=None, errors=None, newline=None):
    return _wt(self, data, encoding=encoding or "utf-8", errors=errors, newline=newline)


def _read_text(self, encoding=None, errors=None):
    return _rt(self, encoding=encoding or "utf-8", errors=errors)


_pl.Path.write_text, _pl.Path.read_text = _write_text, _read_text
