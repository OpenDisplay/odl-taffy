"""Resolved inputs to the geometry engine."""

from typing import NamedTuple


class Length(NamedTuple):
    """A size in pixels, or a share of the parent where 1.0 is all of it."""

    value: float
    is_share: bool


Tracks = int | list[float]
"""A number of equal columns or rows, or the share of each."""


Size = tuple[Length | None, Length | None]
"""Width and height, or ``None`` where a size is automatic."""


class StyledNode(NamedTuple):
    """One node with its resolved style. ``rust/geometry.rs`` reads the fields by name."""

    parent: int | None
    is_measured: bool
    display: str
    is_column: bool
    wrap: bool
    justify: str
    align: str
    align_self: str | None
    row_gap: float
    column_gap: float
    padding: tuple[float, float, float, float]
    columns: Tracks | None
    rows: Tracks | None
    size: Size
    min_size: Size
    max_size: Size
    aspect_ratio: float | None
    grow: float
    shrink: float
    column_span: int
    row_span: int


Content = tuple[tuple[float, float], tuple[float, float]]
"""Size of the content of a leaf, and how far what is drawn of it reaches."""
