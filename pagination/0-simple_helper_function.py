#!/usr/bin/env python3
"""Module with a helper that computes the index range of a page."""
from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the start and end indexes for the given page and page size."""
    return (page - 1) * page_size, page * page_size
