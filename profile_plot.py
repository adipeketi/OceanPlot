"""
==========================================================
OceanPlot Version : 0.5
File              : profile_plot.py

Purpose:
    Draw one figure containing one or more oceanographic
    profiles against a common Y-axis.

Author:
    OceanPlot Development
==========================================================
"""

import matplotlib.pyplot as plt
import styles


def plot_profiles(df, variables, y_column):

    """
    Plot multiple variables against a common Y-axis.
    """

    # -------------------------------------------------
    # Create Figure
    # -------------------------------------------------

    fig, ax = plt.subplots(
        figsize=(
            styles.FIGURE_WIDTH,
            styles.FIGURE_HEIGHT
        )
    )

    # -------------------------------------------------
    # Plot all selected variables
    # -------------------------------------------------

    for i, variable in enumerate(variables):

        ax.plot(
            df[variable],
            df[y_column],

            linewidth=styles.LINE_WIDTH,

            color=styles.PROFILE_COLORS[
                i % len(styles.PROFILE_COLORS)
            ],

            marker=styles.MARKER,

            markersize=styles.MARKER_SIZE,

            label=variable
        )

    # -------------------------------------------------
    # Oceanographic Convention
    # -------------------------------------------------

    ax.invert_yaxis()

    # -------------------------------------------------
    # Labels
    # -------------------------------------------------

    ax.set_xlabel("")

    ax.set_ylabel(
        y_column,
        fontsize=styles.LABEL_SIZE
    )

    # -------------------------------------------------
    # Tick Marks
    # -------------------------------------------------

    ax.tick_params(
        direction=styles.TICK_DIRECTION,
        length=styles.TICK_LENGTH,
        width=styles.AXIS_WIDTH,
        labelsize=styles.TICK_SIZE
    )

    # -------------------------------------------------
    # Axis Border Thickness
    # -------------------------------------------------

    for spine in ax.spines.values():
        spine.set_linewidth(styles.AXIS_WIDTH)

    # -------------------------------------------------
    # Grid
    # -------------------------------------------------

    ax.grid(
        styles.SHOW_GRID,
        linestyle="--",
        linewidth=0.5,
        alpha=0.5
    )

    # -------------------------------------------------
    # Legend
    # -------------------------------------------------

    ax.legend(
        fontsize=styles.LEGEND_SIZE
    )

    # -------------------------------------------------
    # Layout
    # -------------------------------------------------

    plt.tight_layout()

    # -------------------------------------------------
    # Display
    # -------------------------------------------------

    plt.show()
