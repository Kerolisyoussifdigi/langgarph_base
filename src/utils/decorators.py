"""Common decorators used across nodes"""
from __future__ import annotations

from functools import wraps
from typing import Callable


def noop_decorator(func: Callable) -> Callable:
    @wraps(func)
    def wrapped(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapped
