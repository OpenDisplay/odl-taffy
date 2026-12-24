"""Exercise the Python-facing geometry contract."""

import pytest
from odl_taffy import StyledNode, compute


def node(**changes):
    values = {
        "parent": None,
        "is_measured": False,
        "display": "flex",
        "is_column": False,
        "wrap": False,
        "justify": "start",
        "align": "start",
        "align_self": None,
        "row_gap": 0.0,
        "column_gap": 0.0,
        "padding": (0.0, 0.0, 0.0, 0.0),
        "columns": None,
        "rows": None,
        "size": (None, None),
        "min_size": (None, None),
        "max_size": (None, None),
        "aspect_ratio": None,
        "grow": 0.0,
        "shrink": 1.0,
        "column_span": 1,
        "row_span": 1,
    }
    values.update(changes)
    return StyledNode(**values)


def test_measured_child_is_laid_out():
    nodes = [node(), node(parent=0, is_measured=True)]
    frames = compute(nodes, 100.0, 50.0, lambda *_: ((20.0, 10.0), (20.0, 10.0)), 1000)
    assert frames is not None
    assert frames[1][0] == (0.0, 0.0, 20.0, 10.0)


def test_work_limit_stops_layout():
    assert compute([node()], 100.0, 50.0, lambda *_: ((0.0, 0.0), (0.0, 0.0)), 0) is None


def test_invalid_parent_is_an_error():
    with pytest.raises(RuntimeError, match="root must come first"):
        compute([node(parent=0)], 100.0, 50.0, lambda *_: ((0.0, 0.0), (0.0, 0.0)), 1000)


def test_measurement_errors_reach_the_caller():
    def measure(*args):
        raise ValueError("missing metrics")

    with pytest.raises(ValueError, match="missing metrics"):
        compute([node(is_measured=True)], 100, 50, measure, 1000)
