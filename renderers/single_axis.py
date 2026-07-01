"""
==========================================================

OceanPlot

Renderer

Single Axis

Version : 0.7

==========================================================
"""

import matplotlib.pyplot as plt
import styles


def plot_profiles(profiles, transparent=False):

    """
    Plot one or more profiles on a common X-axis.
    Every profile contains its own dataframe and
    its own X/Y columns.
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

    if transparent:
        fig.patch.set_facecolor('none')
        ax.set_facecolor('none')

    # -------------------------------------------------
    # Plot Profiles
    # -------------------------------------------------

    for i, profile in enumerate(profiles):

        ax.plot(

            profile.dataframe[profile.x_column],

            profile.dataframe[profile.y_column],

            linewidth=profile.linewidth,

            linestyle=profile.linestyle,

            marker=profile.marker,

            color=styles.PROFILE_COLORS[
                i % len(styles.PROFILE_COLORS)
            ],

            markersize=styles.MARKER_SIZE,

            label=profile.get_display_name()

        )

    # -------------------------------------------------
    # Oceanographic Convention
    # -------------------------------------------------

    ax.invert_yaxis()

    # -------------------------------------------------
    # Labels
    # -------------------------------------------------

    if len(profiles) > 0:

        ax.set_ylabel(

            profiles[0].y_column,

            fontsize=styles.LABEL_SIZE

        )

    ax.set_xlabel("")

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
    # Axis Border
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

    fig.patch.set_alpha(0 if transparent else 1)

    # -------------------------------------------------
    # Show
    # -------------------------------------------------

    plt.show()

    return fig
