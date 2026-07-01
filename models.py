"""
models.py
----------------------------

Data models for Ocean Profile Plotter
"""

from dataclasses import dataclass, field
import pandas as pd


# ==========================================================
# CURVE
# ==========================================================

@dataclass
class Curve:
    """
    Represents one plotted profile.
    """

    # Original column names (for GUI/project file)
    depth_column: str = ""
    value_column: str = ""

    # Actual data
    depth: pd.Series | None = None
    values: pd.Series | None = None

    # Display
    label: str = ""
    unit: str = ""

    # Style
    color: str = "blue"
    linewidth: float = 2.0
    linestyle: str = "-"
    marker: str = ""

    visible: bool = True


# ==========================================================
# AXIS
# ==========================================================

@dataclass
class Axis:
    """
    One X-axis.
    """

    label: str = ""

    unit: str = ""

    position: str = "top"

    xmin: float | None = None
    xmax: float | None = None

    log_scale: bool = False

    invert: bool = False

    curves: list[Curve] = field(default_factory=list)


# ==========================================================
# PANEL
# ==========================================================

@dataclass
class Panel:
    """
    One profile panel.
    """

    title: str = ""

    axes: list[Axis] = field(default_factory=list)

    show_depth_axis: bool = True


# ==========================================================
# FIGURE
# ==========================================================

@dataclass
class FigureProject:
    """
    Complete figure.
    """

    panels: list[Panel] = field(default_factory=list)

    depth_min: float | None = None
    depth_max: float | None = None

    dpi: int = 300

    share_depth: bool = True
