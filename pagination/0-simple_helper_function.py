#!/usr/bin/env python3
"""Module that provides a helper function for paginating a dataset."""

from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the start and end indexes for the given pagination parameters.

    Page numbers are 1-indexed, so the first page is page 1.
    """
    start = (page - 1) * page_size
    end = start + page_size
    return (start, end)
