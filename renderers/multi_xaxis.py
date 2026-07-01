"""
==========================================================
OceanPlot

Renderer : Multiple X-Axes

OceanPlot Version : 0.6
==========================================================
"""

import matplotlib.pyplot as plt
import styles


def plot_multi_xaxis(profiles, transparent=False):

    if len(profiles) == 0:
        return

    # -------------------------------------------------
    # Create Figure
    # -------------------------------------------------

    fig, ax0 = plt.subplots(
        figsize=(
            styles.FIGURE_WIDTH,
            styles.FIGURE_HEIGHT
        )
    )

    if transparent:
        fig.patch.set_facecolor('none')
        ax0.set_facecolor('none')

    axes = []

    # -------------------------------------------------
    # Create Axes
    # -------------------------------------------------

    for i in range(len(profiles)):

        if i == 0:

            axis = ax0

        else:

            axis = ax0.twiny()

            offset = 1.0 + (i - 1) * 0.10

            axis.spines["top"].set_position(("axes", offset))

        if transparent:
            axis.set_facecolor("none")

        axes.append(axis)

    # -------------------------------------------------
    # Plot Profiles
    # -------------------------------------------------

    for i, profile in enumerate(profiles):

        color = styles.PROFILE_COLORS[
            i % len(styles.PROFILE_COLORS)
        ]

        axis = axes[i]

        axis.plot(

            profile.dataframe[profile.x_column],

            profile.dataframe[profile.y_column],

            linewidth=profile.linewidth,

            color=color,

            marker=profile.marker if profile.marker else styles.MARKER,

            markersize=styles.MARKER_SIZE

        )

        axis.set_xlabel(

            profile.label if profile.label else profile.x_column,

            fontsize=styles.LABEL_SIZE,

            color=color

        )

        axis.tick_params(

            axis="x",

            colors=color,

            direction=styles.TICK_DIRECTION,

            length=styles.TICK_LENGTH,

            width=styles.AXIS_WIDTH,

            labelsize=styles.TICK_SIZE

        )

        axis.spines["top"].set_color(color)
        axis.spines["top"].set_linewidth(styles.AXIS_WIDTH)

    # -------------------------------------------------
    # Common Y Axis
    # -------------------------------------------------

    ax0.set_ylabel(

        profiles[0].y_column,

        fontsize=styles.LABEL_SIZE

    )

    ax0.invert_yaxis()

    ax0.tick_params(

        axis="y",

        direction=styles.TICK_DIRECTION,

        length=styles.TICK_LENGTH,

        width=styles.AXIS_WIDTH,

        labelsize=styles.TICK_SIZE

    )

    # -------------------------------------------------
    # Left Axis Thickness
    # -------------------------------------------------

    ax0.spines["left"].set_linewidth(styles.AXIS_WIDTH)

    ax0.spines["bottom"].set_linewidth(styles.AXIS_WIDTH)

    # -------------------------------------------------
    # Grid

    # (only on the first axis)

    # -------------------------------------------------

    ax0.grid(

        styles.SHOW_GRID,

        linestyle="--",

        linewidth=0.5,

        alpha=0.5

    )

    # -------------------------------------------------

    plt.tight_layout()

    fig.patch.set_alpha(0 if transparent else 1)

    plt.show()

    return fig
